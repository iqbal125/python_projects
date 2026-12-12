import requests
from bs4 import BeautifulSoup


def print_secret_message(doc_url: str) -> None:
    response = requests.get(doc_url)
    response.raise_for_status()
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")
    if not table:
        raise ValueError("No table found in the provided Google Doc.")

    grid: dict[tuple[int, int], str] = {}
    max_x = 0
    max_y = 0

    for row in table.find_all("tr"):
        cells = row.find_all(["td", "th"])
        if len(cells) < 3:
            continue

        x_text = cells[0].get_text(strip=True)
        char = cells[1].get_text(strip=True)
        y_text = cells[2].get_text(strip=True)

        try:
            x = int(x_text)
            y = int(y_text)
        except ValueError:
            continue

        grid[(x, y)] = char
        if x > max_x:
            max_x = x
        if y > max_y:
            max_y = y

    if not grid:
        return

    for y in range(max_y, -1, -1):
        line = "".join(grid.get((x, y), " ") for x in range(max_x + 1))
        print(line)


doc_string = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
print_secret_message(doc_string)
