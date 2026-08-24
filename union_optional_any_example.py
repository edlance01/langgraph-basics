from typing import Union, Optional, Any

space_nouns: list[str] = ["astronaut", "alien", "rocket", "comet"]
ocean_nouns: list[str] = ["submarine", "alien", "submariner", "comet"]

def combine_list(list_a: list[str], list_b: list[str]) -> list[str]:

    unique_words = list(set(list_a).union(set(list_b)))

    return unique_words

def square(x: Union[int, float]) -> float:
    return x * x

def nice_message(name: Optional[str]) -> None:
    if name is None:
        print("Hello, stranger!")
    else:
        print(f"Hello, {name}!")

def print_value(value: Any):
    print(f"The value is: {value}")

def lambda_example():
    # Example of a lambda function that takes an int and returns its square
    square_lambda = lambda x: x * x
    print(square_lambda(4))  # Output: 16

    nums = [1,2,3,4]
    squared_nums = list(map(lambda x: x * x, nums))
    print(squared_nums)  # Output: [1, 4, 9,16]
                 

if __name__ == "__main__":
    print(combine_list(space_nouns, ocean_nouns))

    # note our square function can take both int and float types
    print(square(5))
    print(square(2.1)) 

    print(nice_message("Alice"))
    anon = None
    print(nice_message(anon))

    print_value(True)

    lambda_example()

