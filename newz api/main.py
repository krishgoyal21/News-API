#enemurates also addes indes in the output

import requests
query = input("In what type of newz you are intrested in today ? \n")
api = "efcdb1c174714102b73795f3f68b9cc9"

url = f"https://newsapi.org/v2/everything?q={query}&from=2025-07-17&to=2025-07-17&sortBy=popularity&apiKey={api}"
print(url)
c = requests.get(url)
data = c.json()
articles = data["articles"]

for index ,  article in enumerate(articles):
    print(index + 1 , article["title"] , article["url"])
    print("\n***************************************\n")