
# import requests
# from bs4 import BeautifulSoup as bs
# import lxml 

# URL = 'https://turbo.kg/'

# response = requests.get(URL)

# html = response.content

# soup = bs(html,'lxml')

# cars = soup.find_all('div', class_ = 'media-item card')

# data =[]
# for car in cars:
#     year = car.find('p', class_='mb-1').find_all('b')[0].text

#     price = car.find('p', class_='mb-1').find_all('b')[1].text
#     img = 'https://turbo.kg/' + car.find('img').get('src')
#     data.append({"Год":year, "Цена":price, "Фото":img})
    
# print (data)


# Стянуть с сайта turbokg год, цену и фотографию машин

# Сохранить в json файл

# Сделать аналитику по ценам(max, min, mean), годам(max, mix, каких машин в годе больше)

import requests
import lxml
from bs4 import BeautifulSoup as bs
import json

# Заходим на сайт, иследуем наш сайт, находим страницу с нужной информацией
URL = 'https://turbo.kg/?page='
count = 1
while count <= 30:
    # Стянуть с этой страницы всю информацию
    response = requests.get(URL+str(count)) # 'https://turbo.kg/?page=' + '2' -> https://turbo.kg/?page=2
    # Со всей сятнутой информации мы вытаскиваем именно html код
    html = response.content
    # Обработка html кода при помощи bs4 паралельно добавляем lxml инструмент, чтобы можно было точечено находить информацию
    soup = bs(html, 'lxml')
    # Ищем тег из обработанного html в котором находится нужная информация (1,2,3,4,5)
    cars = soup.find_all('div', class_='media-item card') # ['html_car', 'html_car', ...]
    data = []   
    for car in cars:
        html_with_year_price = car.find('p', class_='mb-1').find_all('b') # ['b', 'b']
        if len(html_with_year_price) == 1:
            year = None
            price = html_with_year_price[0].text
        else:
            year = html_with_year_price[0].text
            price = html_with_year_price[1].text
        img = car.find('a', class_='d-block').find('img').get('src')
        data.append({'year':year, 'price':price, 'img':img}) 
    print('Парсится страница:', count)
    with open(f'cars_data/cars_{count}.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    count += 1




# Проходимся по найденной информации и вытаскиваем те теги в которых хранится конкретная информация (название машины, цена)
# Мы сохраняем в файл и делаем аналитику(либо без сохранения в файл делаем сразу аналитику)

    

    
    
   


# Стянуть с сайта turbokg год, цену и фотографию машин

# Сохранить в json файл

# Сделать аналитику по ценам(max, min, mean), годам(max, mix, каких машин в годе больше)
