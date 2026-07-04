# Спарсить любую категорию на сайте https://books.toscrape.com/catalogue/category/books_1/index.html
# Стянуть название книги, цену и картинку, сохранить в json

import requests
import lxml
from bs4 import BeautifulSoup as bs
import json


# категория Mistery

URL = 'https://books.toscrape.com/catalogue/category/books/mystery_3/page-'


data =[]
count = 1

while count <= 2:

    response = requests.get(URL+str(count) + '.html')

    html = response.content

    soup = bs(html,'lxml')

    books = soup.find_all('article', class_ = 'product_pod')

    for book in books:
        title = book.find('h3').find('a').get('title')
        price = book.find('p', class_='price_color').text
        img = 'https://books.toscrape.com/'+ book.find('img').get('src')
        data.append({"Название":title, "Цена":price, "Картинка":img})
    
    print('Парсится страница', count)
    count += 1



with open('books.json', 'w', encoding='utf-8') as f:
    json.dump (data, f, ensure_ascii=False, indent=4)


