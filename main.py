import requests

query = input("Enter the topic of news you want to read: ")
api = "be94690bd1074c33a2449ebedb6970e3"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-07-18&sortBy=publishedAt&apiKey={api}"
print("Fetching:", url)

r = requests.get(url)
data = r.json()
# print(data)
articles = data["articles"]

# Start building HTML
html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Trust News Website</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f4f9ff;
        }

        h1 {
            background: linear-gradient(45deg, #ff4d4d, #ff9900);
            color: white;
            padding: 25px;
            text-align: center;
            font-size: 35px;
            font-weight: bold;
        }
        h2 {
            background: linear-gradient(45deg, #ff4d4d, #0ac856);
            color: white;
            padding: 25px;
            text-align: center;
            font-size: 35px;
            font-weight: bold;
        }

        .container {
            width: 90%;
            margin: auto;
            padding: 20px 0;
        }

        .news-card {
            background: white;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            border-left: 10px solid #0673c2;
            transition: 0.3s;
        }

        .news-card:hover {
            transform: scale(1.02);
            border-left-color: #cd08df;
        }

        .title {
            font-size: 24px;
            font-weight: bold;
            color: #070606;
        }

        .description {
            font-size: 20px;
            color: #3c0202;
            margin: 10px 0;
        }

        a {
            text-decoration: none;
            color: #af0707;
            font-weight: bold;
        }

        a:hover {
            color: #0aad74;
        }

        footer {
            background: #1d0202;
            color: white;
            text-align: center;
            padding: 15px;
            margin-top: 20px;
        }
    </style>
</head>
<body>

<h1>🔥 <b><u><i>Welcome to Trust News</i></u></b> 🔥</h1> 
<h2> News for today: """ + query + """ </h2>

<div class="container">
"""

# Add every article to the HTML
for article in articles:
    title = article.get("title", "No Title Available")
    description = article.get("description", "No Description Available")
    link = article.get("url", "#")
    
    html += f"""
    <div class="container">
        <div class="news-card">
            <div class="title">{title}</div>
            <div class="description">{description}</div>
            <a href="{link}" target="_blank">Read Full Article →</a>
        </div>
    </div>
    """

# Close HTML
html += """
</div>

<footer>Thanks for Reading 2025</footer>

</body>
</html>
"""

# Write to file
with open("news.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✔ News website generated successfully!")
print("→ Open 'news.html' in your browser.")
