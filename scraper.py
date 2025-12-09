from bs4 import BeautifulSoup

# قراءة HTML محلي
with open('example.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

headings = soup.find_all(['h1', 'h2', 'h3'])
print("Top 5 headings from the page:")
for i, heading in enumerate(headings[:5], start=1):
    print(f"{i}. {heading.get_text(strip=True)}")
