import requests
api_key = "05b52a4101c14c1c9334425078342766"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2025-08-24&sortBy=publishedAt&apiKey="
       "05b52a4101c14c1c9334425078342766")
# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

#Access the article titles adn description
for article in content["articles"]:
    print(article["author"])
    print(article["description"])