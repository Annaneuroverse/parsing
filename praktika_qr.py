import requests
from bs4 import BeautifulSoup as bs
import lxml

URL = 'https://enter.kg'

response = requests.get(URL)

html = response.text

soup = bs(html,'lxml')

qr = soup.find('img', alt='odengi')

link = 'https://enter.kg' + qr.get('src')

print (link)


currency = soup.find('div', id='mod_currency').text
print (currency)


info = soup.find('div', class_='customtopinfo').text
print (info)



# ___________________________________________________________

import requests
from bs4 import BeautifulSoup as bs
import lxml 


response = requests.get('https://enter.kg/')
html = response.content
soup = bs(html, 'lxml')
print(soup.find('div', class_='moduletable').text)
print('https://enter.kg' + soup.find('div', class_='custom').find('img').get('src'))
print(soup.find('div', class_='customtopinfo').find_all('div')[0].text)




