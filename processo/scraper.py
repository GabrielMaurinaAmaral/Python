import requests
from bs4 import BeautifulSoup

def scrape_bianca_home():
    url = 'https://bianca.com'
    response = requests.get(url)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        title = soup.find('title').text
        
        return {'title': title}
    else:
        print("Falha ao acessar o site")
        return None
