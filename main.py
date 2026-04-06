from bs4 import BeautifulSoup
import requests

link = "https://coinmarketcap.com/"
request = requests.get(link)
site = BeautifulSoup(request.text, "html.parser")

criptos = {}

for i in range(10):
    try:
        names = site.find_all(class_='coin-item-name')
        name = names[i].text

        prices = site.find_all(class_='ilZTOW')
        price = prices[i].text

        percentages = site.find_all(class_='sc-d5c03ba0-0')
        var_7d  = percentages[i * 3].text
        var_24h = percentages[i * 3 + 1].text
        var_1h  = percentages[i * 3 + 2].text

        market_caps = site.find_all(class_='jfwGHx')
        market_cap = market_caps[i].text

        volumes_24h = site.find_all(class_='font_weight_500')
        volume_24h = volumes_24h[i].text

        criptos[name] = {
            'Price': price,
            '1h %': var_1h,
            '24h %': var_24h,
            '7d %': var_7d,
            'Market Cap': market_cap,
            'Volume 24h': volume_24h
        }

    except (AttributeError, IndexError):
        break

print(criptos)