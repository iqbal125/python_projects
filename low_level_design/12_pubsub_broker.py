"""
Pub/Sub Message Broker  [Medium]
Concepts: Observer pattern, topics & subscriptions, fault isolation, dead-letter queue, ordering, thread-safety

Prompt:
    "Design an in-memory publish/subscribe message broker. Publishers send
    messages to named topics; every subscriber of a topic receives every
    message published after it subscribed."

Requirements:
    1. create_topic(name); duplicate -> ValueError. Publishing/subscribing to an
       unknown topic -> TopicNotFoundError.
    2. subscribe(topic, subscriber_id, handler) registers a push handler
       Callable[[Message], None]. The same subscriber_id twice on a topic ->
       ValueError. unsubscribe(topic, subscriber_id) -> bool.
    3. publish(topic, payload) -> Message with a broker-wide increasing integer
       id (starting at 1), topic, payload, timestamp (from injectable clock).
       Delivery is synchronous inside publish(), to subscribers in subscription
       order. Each subscriber sees messages of a topic in publish order.
    4. A subscriber only receives messages published after it subscribed and
       before it unsubscribed.
    5. If a handler raises, other subscribers still get the message; the
       (subscriber_id, message) pair goes to the topic's dead-letter list:
       dead_letters(topic) -> list[tuple[str, Message]].
    6. Topics are independent: a subscriber of "a" never sees messages of "b".

Out of scope / assumptions:
    - Persistence, wildcard topics, consumer groups.

Follow-ups (discuss or extend):
    - At-least-once delivery: pull-based poll(topic, subscriber_id) +
      ack(message_id); un-acked messages are redelivered after a visibility
      timeout. What does a subscriber need to be idempotent?
    - Async delivery: one queue + worker thread per subscriber so a slow
      subscriber doesn't block publishers. Backpressure? bounded queues?
    - Retries with exponential backoff before dead-lettering.
    - Consumer groups (each message to one member of a group) / partitions
      for ordering at scale (Kafka model).

Suggested entities (try first without peeking!):
    Message (dataclass)   - id, topic, payload, timestamp
    Subscription          - subscriber_id + handler
    Topic                 - name, ordered subscriptions, dead letters
    Broker                - topic registry, id generator, publish/subscribe
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


class TopicNotFoundError(KeyError):
    pass


@dataclass(frozen=True)
class Message:
    id: int
    topic: str
    payload: Any
    timestamp: float


Handler = Callable[[Message], None]


@dataclass
class Subscription:
    subscriber_id: str
    handler: Handler


class Topic:
    def __init__(self, name: str) -> None:
        raise NotImplementedError


class Broker:
    def __init__(self, clock: Callable[[], float] = time.time) -> None:
        raise NotImplementedError

    def create_topic(self, name: str) -> None:
        raise NotImplementedError

    def subscribe(self, topic: str, subscriber_id: str, handler: Handler) -> Subscription:
        raise NotImplementedError

    def unsubscribe(self, topic: str, subscriber_id: str) -> bool:
        raise NotImplementedError

    def publish(self, topic: str, payload: Any) -> Message:
        raise NotImplementedError

    def dead_letters(self, topic: str) -> list[tuple[str, Message]]:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    now = [100.0]
    broker = Broker(clock=lambda: now[0])
    broker.create_topic("orders")
    broker.create_topic("payments")
    try:
        broker.create_topic("orders")
        raise AssertionError("duplicate topic")
    except ValueError:
        pass

    inbox: dict[str, list[Any]] = {"billing": [], "shipping": [], "audit": []}
    broker.subscribe("orders", "billing", lambda m: inbox["billing"].append(m.payload))
    m1 = broker.publish("orders", {"id": 1})
    assert m1.id == 1 and m1.topic == "orders" and m1.timestamp == 100.0

    broker.subscribe("orders", "shipping", lambda m: inbox["shipping"].append(m.payload))
    try:
        broker.subscribe("orders", "shipping", lambda m: None)
        raise AssertionError("duplicate subscriber")
    except ValueError:
        pass

    now[0] = 101.0
    m2 = broker.publish("orders", {"id": 2})
    assert m2.id == 2
    assert inbox["billing"] == [{"id": 1}, {"id": 2}]
    assert inbox["shipping"] == [{"id": 2}]  # only after subscribing

    broker.subscribe("payments", "audit", lambda m: inbox["audit"].append(m.payload))
    m3 = broker.publish("payments", "paid")
    assert m3.id == 3  # broker-wide ids
    assert inbox["audit"] == ["paid"] and "paid" not in inbox["billing"]

    # failing subscriber is isolated and dead-lettered
    order: list[str] = []

    def flaky(m: Message) -> None:
        order.append("flaky")
        raise RuntimeError("boom")

    broker.subscribe("payments", "flaky", flaky)
    broker.subscribe("payments", "after", lambda m: order.append("after"))
    m4 = broker.publish("payments", "refund")
    assert order == ["flaky", "after"]  # subscription order, others still delivered
    assert inbox["audit"] == ["paid", "refund"]
    assert broker.dead_letters("payments") == [("flaky", m4)]
    assert broker.dead_letters("orders") == []

    assert broker.unsubscribe("orders", "billing") is True
    assert broker.unsubscribe("orders", "billing") is False
    broker.publish("orders", {"id": 3})
    assert inbox["billing"] == [{"id": 1}, {"id": 2}]
    assert inbox["shipping"] == [{"id": 2}, {"id": 3}]

    for bad in (lambda: broker.publish("nope", 1), lambda: broker.subscribe("nope", "x", lambda m: None)):
        try:
            bad()
            raise AssertionError("unknown topic")
        except TopicNotFoundError:
            pass
    print("pub/sub scenario passed")


if __name__ == "__main__":
    run_scenario()
