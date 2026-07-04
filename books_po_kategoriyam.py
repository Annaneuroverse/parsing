import lxml
import requests
from bs4 import BeautifulSoup as bs
import json

URL = 'https://books.toscrape.com/catalogue/category/books/travel_2/index.html'

response = requests.get(URL)
html = response.content
soup = bs(html, 'lxml')
categories = soup.find('ul', class_='nav nav-list').find_all('li') # [li, li, li]
for category in categories:
    category_link = category.find('a').get('href').replace('../', '') 
    category_title = category.find('a').text.replace('\n', '').strip()
    URL = f'https://books.toscrape.com/catalogue/category/books/{category_link}'
    response = requests.get(URL)
    html = response.content
    soup = bs(html, 'lxml')
    data = []
    pagination_text = soup.find('li', class_='current')
    next_ = soup.find('li', class_='next')
    count = 1
    if pagination_text and next_:
        while pagination_text != None and next_ != None:
            URL = f'https://books.toscrape.com/catalogue/category/books/{category_link}'.replace('index.html', '') + f'page-{count}.html'
            print(URL)
            response = requests.get(URL)
            html = response.content
            soup = bs(html, 'lxml')
            books = soup.find_all  ('article', class_='product_pod') # [li, li, li, li]
                

            for book in books:
                img = book.find('img').get('src').replace('../../../../', 'https://books.toscrape.com/')
                title = book.find('h3').text
                price = round(float(book.find('p', class_='price_color').text[1:]) * 117.50)
                data.append({"title":title, "price":price, "img":img})
            print(data)
            
            count+=1
            pagination_text = soup.find('li', class_='current')
            next_ = soup.find('li', class_='next')
        with open(f'categories/{category_title}.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    else:
        books = soup.find_all  ('article', class_='product_pod') # [li, li, li, li]
                

        for book in books:
            img = book.find('img').get('src').replace('../../../../', 'https://books.toscrape.com/')
            title = book.find('h3').text
            price = round(float(book.find('p', class_='price_color').text[1:]) * 117.50)
            data.append({"title":title, "price":price, "img":img})


#Спарсите каждую категорию на сайте книг
