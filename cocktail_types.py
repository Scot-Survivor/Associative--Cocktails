import typing

from dataclasses import dataclass

@dataclass
class Unit:
    name: str

@dataclass
class Ingredient:
    name: str

@dataclass
class Cocktail:
    name: str
    ingredients: typing.List[Ingredient]
    cocktail_url: str
    cocktail_img_url: str
