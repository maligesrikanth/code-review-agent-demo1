import os


def divide(a, b):
    return a / b


def calculate_total(items=[]):
    items.append(100)
    return sum(items)


def get_user_name(user):
    return user["name"]


print(divide(10, 0))
print(calculate_total())
print(get_user_name({}))
