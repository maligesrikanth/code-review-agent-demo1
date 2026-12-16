import os


def divide(a, b):
    return a / b


def get_customer_name(customer):
    return customer["name"]


def add_item(item, items=[]):
    items.append(item)
    return items


print(divide(10, 0))
