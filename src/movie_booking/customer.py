"""Customer model."""


class Customer:  # pylint: disable=too-few-public-methods
    """A customer who wants to book tickets."""

    def __init__(self, name, age):
        self.name = name
        self.age = age
