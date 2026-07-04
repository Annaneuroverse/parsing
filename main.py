import requests
from bs4 import BeautifulSoup as bs
import lxml 
import json


# Заходим на сайт, иследуем наш сайт, находим страницу с нужной информацией
URL = 'https://enter.kg/computers/noutbuki_bishkek'


# Стянуть с этой страницы всю информацию
response = requests.get(URL)


# Со всей стянутой информации мы вытаскиваем именно html код
html = response.content


# Обработка html кода при помощи bs4 паралельно добавляем lxml инструмент, чтобы можно было точечено находить информацию
soup = bs(html,'lxml')


# Ищем тег из обработанного html в котором находится нужная информация (1,2,3,4,5)
noutbuki = soup.find_all('div', class_ = 'row')


# Проходимся по найденной информации и вытаскиваем те теги в которых хранится конкретная информация (название машины, цена)
data =[]
for noutbuk in noutbuki:
    title = noutbuk.find('span', class_='prouct_name').text
    price = noutbuk.find('span', class_='price').text
    img = 'https://enter.kg' + noutbuk.find('img').get('src')
    data.append({"Название":title, "Цена":price, "Картинка":img})
   
print (data)

# Мы сохраняем в файл и делаем аналитику(либо без сохранения в файл делаем сразу аналитику)
with open('noutbuki.json', 'w', encoding='utf-8') as f:
    json.dump (data, f, ensure_ascii=False, indent=4)
          


