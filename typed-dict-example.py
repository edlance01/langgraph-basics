from typing import TypedDict

class Person(TypedDict):
    name: str 
    shoe_size: int
    email: str


if __name__ == "__main__":
    person: Person = {
        "name": "John Doe",
        "shoe_size": 42,
        "email": "john.doe@example.com"
    }

    print(person)
