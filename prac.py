import requests
from bs4 import BeautifulSoup


def print_secret_message(url: str) -> None:
    """
    Downloads a published Google Doc containing a table of:
        x-coordinate | Character | y-coordinate

    and prints the corresponding character grid.
    """

    # Download document
    response = requests.get(url)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    rows = soup.find_all("tr")

    points = []
    max_x = 0
    max_y = 0

    # Skip header row
    for row in rows[1:]:
        cols = row.find_all(["td", "th"])

        if len(cols) != 3:
            continue

        try:
            x = int(cols[0].get_text(strip=True))
            char = cols[1].get_text()
            y = int(cols[2].get_text(strip=True))
        except ValueError:
            continue

        points.append((x, y, char))

        max_x = max(max_x, x)
        max_y = max(max_y, y)

    # Create blank grid
    grid = [[" " for _ in range(max_x + 1)]
            for _ in range(max_y + 1)]

    # Place characters
    for x, y, char in points:
        grid[y][x] = char

    # Print grid
    for row in grid:
        print("".join(row))


# Example
if __name__ == "__main__":
    url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
    print_secret_message(url)