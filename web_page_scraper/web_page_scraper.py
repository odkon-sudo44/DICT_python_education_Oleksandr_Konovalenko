import string
import requests
from bs4 import BeautifulSoup
import os


def save_article_content(text, file_name, folder):
    full_path = os.path.join(folder, f"{file_name}.txt")
    with open(full_path, "wb") as file:
        file.write(text.encode('utf-8'))


def title_correction(title_to_correct):
    title_to_return = title_to_correct.translate(str.maketrans('', '', string.punctuation))
    return title_to_return.strip().replace(' ', '_')


def make_folder(amount_of_folder):
    directory_name = f"Page_{amount_of_folder}"
    try:
        if not os.path.exists(directory_name):
            os.mkdir(directory_name)
    except Exception:
        pass
    return directory_name


type_of_article = input("Enter the type of article to scrape: ")
amount_of_pages = input("Enter the number of pages to scrape: ")

try:
    amount_of_pages = int(amount_of_pages)
    if amount_of_pages < 1:
        raise ValueError("Amount of pages must be a positive integer")
except ValueError as e:
    print(e)
    exit()

headers = {'Accept-Language': 'en-US,en;q=0.5', 'User-Agent': 'Mozilla/5.0'}

while amount_of_pages > 0:
    file_path = make_folder(amount_of_pages)
    try:
        url = f"https://www.nature.com/nature/articles?searchType=journalSearch&sort=PubDate&type={type_of_article}&year=2022&page={amount_of_pages}"
        response = requests.get(url, headers=headers)
    except Exception as e:
        print(e)
    else:
        soup = BeautifulSoup(response.content, "html.parser")
        articles = soup.find_all("article")
        for article in articles:
            type_tag = article.find("span", {"data-test": "article.type"})
            if type_tag and type_tag.text.strip() == type_of_article:

                link_node = article.find("a")
                if not link_node: continue

                link = f'https://www.nature.com{link_node["href"]}'
                res = requests.get(link, headers=headers)
                article_soup = BeautifulSoup(res.content, "html.parser")


                try:
                    body_content = article_soup.find('div', class_=lambda x: x and 'c-article-teaser-text' in x)
                    article_content = body_content.text.strip() if body_content else ""

                    h1_tag = article_soup.find("h1")
                    if h1_tag:
                        title = title_correction(h1_tag.text.strip())
                        save_article_content(article_content, title, file_path)
                except Exception as e:
                    print(f"Error processing article: {e}")

    amount_of_pages -= 1

print("Saved all articles.")