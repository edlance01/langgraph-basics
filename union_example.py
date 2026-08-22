
from typing import Union

space_nouns: list[str] = ["astronaut", "alien", "rocket", "comet"]
ocean_nouns: list[str] = ["submarine", "alien", "submariner", "comet"]

def combine_list(list_a: list[str], list_b: list[str]) -> list[str]:

    unique_words = list(set(list_a).union(set(list_b)))

    return unique_words


if __name__ == "__main__":
    print(combine_list(space_nouns, ocean_nouns))