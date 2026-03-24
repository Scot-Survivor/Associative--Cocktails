import re
import pickle
import typing

from tqdm import tqdm
from urllib.parse import urljoin
from bs4 import BeautifulSoup, Tag
from seleniumbase import SB, BaseCase
from cocktail_types import Cocktail, Ingredient

URL_BASE = "https://www.diffordsguide.com"
PAGE_FMT = "https://www.diffordsguide.com/cocktails/search?s=1&g%5Bdg%5D=1&a=35&na=1&cal=425&gid=all&p={page}"
INGREDIENT_BASE = {}

def _get_category(sb: BaseCase, ingredient_page: str) -> str:
    pass

def fetch_ingredient_mapping(sb: BaseCase, cocktail_page: str) -> typing.List[Ingredient]:
    found = []
    sb.goto(cocktail_page)
    html_content = BeautifulSoup(sb.get_html(), features="lxml")
    ingredients = html_content.find("table", class_="legacy-ingredients-table").find_all("tr")
    for ingredient in ingredients:
        if not isinstance(ingredient, Tag):
            continue
        link = urljoin(URL_BASE, ingredient.find("a").get("href"))
        ingredient_name = ingredient.find("a").text
        category = _get_category(sb, link)
        found.append()
    return found

def main():
    # find total pages
    found_cocktails = []
    with SB(uc=True, test=False, locale="en", headless2=True,
            do_not_track=True) as sb:
        url_base = PAGE_FMT.format(page=1)
        sb.activate_cdp_mode(url_base)
        html_content = sb.get_html()
        numbers = re.findall(r"([\d,]+)",
                           str(BeautifulSoup(html_content, features="lxml").find("div", class_="content__card").find("p")))
        if len(numbers) > 0:
            total_pages = int(numbers[-1])
            total_cocktails = int(re.sub(r"\W", "", numbers[0]))
        else:
            raise ValueError(f"Could not find total number of pages, setting to 1")
        pbar = tqdm(total=total_cocktails, desc="Loading cocktails")
        seen = set()
        for page_num in range(1, total_pages+1):
            url_base = PAGE_FMT.format(page=page_num)
            if page_num != 1:
                sb.goto(url_base)
                sb.activate_cdp_mode(url_base)
            html_content = BeautifulSoup(sb.get_html(), features="lxml")

            cocktails = html_content.find_all("div", class_="link-box--cocktails")
            for cocktail in cocktails:
                if not isinstance(cocktail, Tag):
                    continue
                image_url = cocktail.find("img").get("src")
                cocktail_url = cocktail.find("a").get("href")
                cocktail_url = urljoin(URL_BASE, cocktail_url)
                if cocktail_url in seen:
                    print(f"DUPLICATE: {cocktail_url}")
                    continue
                else:
                    seen.add(cocktail_url)
                title = str(cocktail.find("h3", class_="link-box__title").text)

                ingredients = list(map(lambda x: Ingredient(x.text.strip()) if isinstance(x, Tag) else None,
                                       cocktail.find_all('div', class_="link-box__ingredient-name")))

                found_cocktails.append(
                    Cocktail(
                        title, ingredients, cocktail_url, image_url
                    )
                )
                pbar.update(1)

    with open("cocktails.pickle", "wb") as f:
        pickle.dump(found_cocktails, f)


if __name__ == "__main__":
    main()
    quit(1)
