"""
Design Twitter  [Medium]  LeetCode #355
https://leetcode.com/problems/design-twitter/
Pattern: Hash maps + heap merge of recent tweets

Prompt:
    Build a simplified Twitter class:
      - Twitter()                             empty service
      - post_tweet(user_id, tweet_id)         user posts a new tweet (tweet ids are unique)
      - get_news_feed(user_id) -> list[int]   up to 10 most recent tweet ids posted by
                                              the user or anyone they follow, newest first
      - follow(follower_id, followee_id)      follower starts following followee
      - unfollow(follower_id, followee_id)    follower stops following followee
    "Most recent" means most recently posted across the whole service.
    Users always see their own tweets; following/unfollowing yourself has no
    effect, and unfollowing someone you don't follow is a no-op.

Examples:
    tw = Twitter()
    tw.post_tweet(1, 5)
    tw.get_news_feed(1) -> [5]
    tw.follow(1, 2)
    tw.post_tweet(2, 6)
    tw.get_news_feed(1) -> [6, 5]
    tw.unfollow(1, 2)
    tw.get_news_feed(1) -> [5]

Constraints:
    - 1 <= user ids <= 500, 0 <= tweet ids <= 10^4
    - Up to 3 * 10^4 calls in total

Target complexity: O(F log F) per feed where F = number of followees, O(total tweets) space
Hint: Stamp each tweet with an increasing counter; merge the newest tweets of each followee with a heap.
"""


class Twitter:
    def __init__(self) -> None:
        pass

    def post_tweet(self, user_id: int, tweet_id: int) -> None:
        pass

    def get_news_feed(self, user_id: int) -> list[int]:
        pass

    def follow(self, follower_id: int, followee_id: int) -> None:
        pass

    def unfollow(self, follower_id: int, followee_id: int) -> None:
        pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    # Each test replays a LeetCode-style op sequence: ops[0] constructs the object.
    tests = [
        (
            ["Twitter", "post_tweet", "get_news_feed", "follow", "post_tweet", "get_news_feed", "unfollow", "get_news_feed"],
            [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]],
            [None, None, [5], None, None, [6, 5], None, [5]],
        ),
        (
            ["Twitter", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "post_tweet", "get_news_feed"],
            [[], [1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7], [1, 8], [1, 9], [1, 10], [1, 11], [1]],
            [None, None, None, None, None, None, None, None, None, None, None, None, [11, 10, 9, 8, 7, 6, 5, 4, 3, 2]],
        ),
        (
            ["Twitter", "post_tweet", "post_tweet", "follow", "post_tweet", "get_news_feed", "get_news_feed", "unfollow", "get_news_feed", "unfollow", "get_news_feed"],
            [[], [1, 101], [2, 201], [1, 2], [1, 102], [1], [2], [1, 1], [1], [2, 1], [2]],
            [None, None, None, None, None, [102, 201, 101], [201], None, [102, 201, 101], None, [201]],
        ),
        (
            ["Twitter", "get_news_feed", "follow", "follow", "post_tweet", "post_tweet", "post_tweet", "get_news_feed"],
            [[], [1], [1, 2], [1, 3], [3, 30], [2, 20], [1, 10], [1]],
            [None, [], None, None, None, None, None, [10, 20, 30]],
        ),
    ]
    passed = 0
    for ops, op_args, expected in tests:
        got: list = []
        try:
            obj = Twitter(*op_args[0])
            got.append(None)
            for op, a in zip(ops[1:], op_args[1:]):
                got.append(getattr(obj, op)(*a))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {ops}")
        print(f"      args:     {op_args}")
        print(f"      got:      {got!r}")
        print(f"      expected: {expected!r}")
    print(f"\n{passed}/{len(tests)} passed")
    return passed == len(tests)


if __name__ == "__main__":
    run_tests()
