import requests
from bs4 import BeautifulSoup

def _parse_doc(doc_url):
  html = requests.get(doc_url).text
  shtml = BeautifulSoup(html, "html.parser")
  parsed = []
  for  tr in shtml.find("table"). find_all("tr"):
    cells = [td.get_text().strip() for td in tr.find_all("td")]
    if len(cells) == 3 and cells[0].isdigit():
      x, char, y = int(cells[0]), cells[1], int(cells[2])
      parsed.append((x, char, y))
  return parsed

def _prepare_grid(rows):
  max_x =  max(x for x, _, y in rows)
  max_y = max( y for x, _, y in rows)
  grid = [[" "] * (max_x + 1) for _ in range(max_y + 1)]
  for x, char, y in rows:
    grid[y][x] = char
  return grid

def _print_grid(grid):
  for row in reversed(grid):
    print("".join(row))

def print_message (doc_url):
  rows = _parse_doc(doc_url)
  grid = _prepare_grid(rows)
  _print_grid(grid)