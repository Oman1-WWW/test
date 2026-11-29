import requests
from bs4 import BeautifulSoup

data = []

response = requests.get('https://www.ufc.com/athlete/alexander-volkanovski')
response.encoding = 'UTF-8'
print(response.status_code)

soup = BeautifulSoup(response.text, 'html.parser')
print(soup.title.get_text(strip=True))


name = soup.select_one('.hero-profile__name').get_text(strip=True)
record = soup.select_one('.hero-profile__division-body').get_text(strip=True)
strike_accuracy = soup.select_one('/html/body/div[1]/div/main/div[1]/div/div/div/div/div[3]/div/div/div[2]/div[2]/div').get_text(strip=False)
takedowns = soup.select_one('.c-overlap__stats').get_text(strip=True)



print(name, record, strike_accuracy, takedowns)

fighter_data = {}
fighter_data['Name '] = name
fighter_data['Record '] = record
fighter_data['Strike Accuracy'] = strike_accuracy
fighter_data['Takedowns'] = takedowns


data.append(fighter_data)
print(data)
# list_cards = soup.select('.hero-profile__tags')
#
# for card in list_cards:
#     card_data = {}
#     card_data['Name '] = card.select_one('.hero-profile__name')['h1'].get_text(strip=True)


    # card_data['href'] = card.select_one('div')['dt']
    # card_data['price'] = card.select_one('.price_color').get_text(strip=True)
    # data.append(card_data)
    # print(card.select_one('.price_color').get_text(strip=True))
    # print(card.select_one('h3 a')['title'])
    # print(card.select_one('h3 a')['href'])


print(data)