#!/usr/bin/env python3

def array_of_names(persons):
    result = []
    for first, last in persons.items():
        result.append(first.capitalize() + " " + last.capitalize())
    return result


persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))
