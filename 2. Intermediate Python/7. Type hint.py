
"""
    Python type hints (also called type annotations) let you indicate what types of values a variable, function parameter, or return value is expected to have.
"""



#? type annotations for variables
x : int = 5                                 #* x is expected to be an integer
y : float = 3.14                            #* y is expected to be a float
z : str = "Hello"                           #* z is expected to be a string
a : bool = True                             #* a is expected to be a boolean
b : list[int] = [1, 2, 3]                   #* b is expected to be a list of integers
c : dict[str, int] = {"one": 1, "two": 2}   #* c is expected to be a dictionary with string keys and integer values
d : tuple[int, str] = (1, "one")            #* d is expected to be a tuple containing an integer and a string, we need to define type for every element in tuple
e : int | None = None                       #* e is expected to be either an integer or None


numbers: list[int] = [1, 2, 3]
names: list[str] = ["Alice", "Bob"]
prices: list[float] = [10.5, 20.5]
flags: list[bool] = [True, False]

#! List containing different types
values: list[int | str] = [1, "Hello", 2, "World"]

#! Empty list
scores: list[float] = []




#? Dictionary type annotations  =  dict[key type, value type]
 
#! String keys and integer values: 
ages: dict[str, int] = {"Alice": 25, "Bob": 30}

#! String keys and float values
prices: dict[str, float] = {"apple": 1.5, "banana": 2.0}

#! Integer keys and string values
users: dict[int, str] = {1: "Alice", 2: "Bob"}

#! String keys and mixed values
user: dict[str, int | str] = {
    "name": "Alice",
    "age": 25
}

#! Empty dictionary
data: dict[str, int] = {}




#? Tuple type annotations

#! Exactly two elements: int, then str
user: tuple[int, str] = (1, "Alice")

#! Exactly three elements
person: tuple[str, int, float] = ("Alice", 25, 55.5)

#! Any number of integers = ... is called ellipsis, it means the tuple can have any number of elements of the specified type
numbers: tuple[int, ...] = (1, 2, 3, 4)

#! Empty tuple
empty: tuple[()] = ()



#? Set type annotations

numbers: set[int] = {1, 2, 3}
names: set[str] = {"Alice", "Bob"}

# Empty set
empty: set[int] = set()




#? Frozenset type annotations

numbers: frozenset[int] = frozenset({1, 2, 3})


#? Union and optional types

# Integer OR string
value: int | str = 10
value = "Hello"

# Integer OR float
number: int | float = 10.5

# Integer OR None
user_id: int | None = None
user_id = 101

# String, integer, OR None
result: str | int | None = None



#? type annotaions for function parameters and return values
# Takes integers and returns an integer
def add(a: int, b: int) -> int:
    return a + b


# Takes strings and returns a string
def greet(name: str) -> str:
    return f"Hello, {name}"


# Takes a float and returns nothing meaningful
def print_price(price: float) -> None:
    print(price)


# Can return a string or None
def find_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Alice"
    return None


# Accepts a list of integers and returns their sum
def calculate_total(numbers: list[int]) -> int:
    return sum(numbers)




#? Common Types

#! any: Represents any type. Use when you don't want to specify a type. 

from typing import Any

value: Any = 10
value = "Hello"
value = [1, 2, 3]


#! literal: Restricts a variable to specific literal values.

from typing import Literal

status: Literal["success", "error", "pending"] = "success"

direction: Literal["left", "right"] = "left"


#! callable: Represents a function or method type. You can specify the argument types and return type.

from typing import Callable

# Function accepts two integers and returns an integer
operation: Callable[[int, int], int] = lambda a, b: a + b

print(operation(5, 3))  # 8


#! itterable: Represents any iterable type (like lists, tuples, sets, etc.). / sequence: Represents a sequence type (like lists or tuples).

from collections.abc import Iterable, Sequence

# Can iterate through integers
def print_numbers(numbers: Iterable[int]) -> None:
    for number in numbers:
        print(number)

# Accepts an ordered sequence of integers
def first_number(numbers: Sequence[int]) -> int:
    return numbers[0]


#! TypeDict: Represents a dictionary type with specified key and value types.

from typing import TypedDict

class User(TypedDict):
    name: str
    age: int
    email: str

user: User = {
    "name": "Alice",
    "age": 25,
    "email": "alice@example.com"
}


#! Type: Represents a type object. You can use it to specify that a variable should be a class or a type.

from typing import Type

def create_instance(cls: Type[int]) -> int:
    return cls("123")

result = create_instance(int)
print(result)  # 123



#? Advanced annotations: generics and custom types

#! Type aliases: You can create type aliases to simplify complex type annotations.

Coordinates = tuple[float, float]
point: Coordinates = (27.7, 85.3)

UserData = dict[str, int | str | None]

user: UserData = {
    "name": "Alice",
    "age": 25,
    "email": None
}



#! Generic functions: You can create generic functions that work with multiple types.

from typing import TypeVar

T = TypeVar("T")

def get_first(items: list[T]) -> T:
    return items[0]

number = get_first([10, 20, 30])       # int
name = get_first(["Alice", "Bob"])     # str



#! protocols: Protocols allow you to define a set of methods that a class must implement, without requiring inheritance.

from typing import Protocol

class HasName(Protocol):
    name: str

def greet_person(person: HasName) -> str:
    return f"Hello, {person.name}"
