import os

import requests
from urllib.parse import urlparse
from dotenv import load_dotenv


def is_shorten_link(link):
    parsed = urlparse(link)
    is_short = False
    if parsed.netloc == 'vk.cc':
        is_short = True
    return is_short


def shorten_link(access_token, link):
    url = 'https://api.vk.com/method/utils.getShortLink'

    payload = {
        'access_token': access_token,
        'url': link,
        'v': '5.199'
    }

    response = requests.post(url, params=payload)
    response.raise_for_status()
    data = response.json()
    short_link = data['response']['short_url']
    return short_link


def count_clicks(access_token, link):
    url = 'https://api.vk.com/method/utils.getLinkStats'
    parsed = urlparse(link)
    path = parsed.path[1:]

    payload = {
        'access_token': access_token,
        'key': path,
        'v': '5.199',
        'interval': 'forever',
        'extended': '0'
    }

    response = requests.post(url, params=payload)
    response.raise_for_status()
    data = response.json()
    clicks = data['response']['stats'][0]['views']
    return clicks


def main():
    load_dotenv()
    access_token = os.getenv('ACCESS_TOKEN')
    link = input('Ссылка для сокращения: ')
    is_short = is_shorten_link(link)

    if is_short == False:
        try:
            short_link = shorten_link(access_token, link)
            print('Короткая ссылка: ', short_link)
        except KeyError:
            print('Некорректная ссылка')
    else:
        try:
            clicks = count_clicks(access_token, link)
            print("Количество переходов по ссылке: ", clicks)
        except NameError:
            print('Не удалось сократить ссылку')


if __name__ == '__main__':
    main()

