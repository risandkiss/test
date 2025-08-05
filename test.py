from curl_cffi import requests

url = 'https://nspd.gov.ru/api/portal-tools/v1/page-assistant/geoportalTectus'

response = requests.get(url, verify=False) #отключил проверку ssl-сертификата,
# потому что сертификат либо самоподписанный либо недоверенный


if response.status_code == 200:
    data = response.json()
    if data['assistant']:
        if data['assistant'] == True:
            print('На сайте есть ассистент')
        elif data['assistant'] == False:
            print('На сайте отсутствует ассистент')
        else:
            print('Ошибка')
    else:
        print('Ошибка')



