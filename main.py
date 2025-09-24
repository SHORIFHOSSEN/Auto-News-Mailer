import requests
from send_email import send_email

api_key = "05b52a4101c14c1c9334425078342766"
url = ("https://newsapi.org/v2/everything?"
       "q=tesla&"
       "from=2025-08-24&sortBy=publishedAt"
       "&apiKey="
       "05b52a4101c14c1c9334425078342766&"
       "language=en")
# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

#Access the article titles adn description
body = ''
for article in content["articles"][0:20]:
    if article['title'] is not None:
        body = ("Subject: Today's news"+
                "\n" +(body + article['title'] + '\n'
                + article['description'] + '\n'
                + article['url'] + 2 * '\n'))

send_email(body)