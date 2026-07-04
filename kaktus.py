import requests 
import lxml
from bs4 import BeautifulSoup as bs
import json
day = 13
while True:
    URL=f'https://kaktus.media/?lable=8&date=2026-06-{day}&order=time'
    response = requests.get(URL)
    html = response.content
    soup = bs(html, 'lxml')

    news = soup.find_all('div', class_='Tag--article')
    data = []
    for new in news:
        time = new.find('div', class_='ArticleItem--time').text.strip()
        img = new.find('img', class_='ArticleItem--image-img').get('src')
        title = new.find('a', class_='ArticleItem--name').text.strip()
        link = new.find('a', class_='ArticleItem--name').get('href')
        data.append({"title":title, "time":time, "img":img, 'link':link})

    news = []

    for new in data:
        print(f'Парсится новость: {new['title']}')
        link = new['link']
        response = requests.get(link)
        html = response.content
        soup = bs(html, 'lxml')
        list_info = soup.find('div', class_='BbCode').find_all('p') # [p, p, p, p, p, p]
        str_info = ''
        for p in list_info:
            str_info = str_info + ' ' + p.text 
        news.append({'title':new['title'], 'time':new['time'], 'img':new['img'], 'info':str_info})

    with open('news.json', 'w', encoding='utf-8') as f:
        json.dump(news, f, ensure_ascii=False, indent=4)

    # Нужно стянуть кол-во просмотров новости в подробной странице и сохранить в новый лист news, 
    # который в свою очередь содержит маленькие словари с информацией о новости
