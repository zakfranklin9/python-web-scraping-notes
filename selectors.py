from bs4 import BeautifulSoup
soup = BeautifulSoup("<div class='item'>Hi</div>", "html.parser")
print(soup.select_one(".item").text)
