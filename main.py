from fastapi import FastAPI

app = FastAPI()

# note list
notes = [
    {
        "id": 1,
        "term": "variable",
        "definition": "A name that stores a value.",
        "js_equivalent": "let / const",
        "tags": ["python", "basics"],
        "learned": True,
    },
    {
        "id": 2,
        "term": "list",
        "definition": "An ordered, changeable collection of items.",
        "js_equivalent": "Array",
        "tags": ["python", "data-structures"],
        "learned": True,
    },
    {
        "id": 3,
        "term": "dictionary",
        "definition": "A collection of key-value pairs.",
        "js_equivalent": "Object",
        "tags": ["python", "data-structures"],
        "learned": True,
    },
    {
        "id": 4,
        "term": "function",
        "definition": "A reusable block of code that runs when called.",
        "js_equivalent": "function / arrow function",
        "tags": ["python", "basics"],
        "learned": False,
    },
    {
        "id": 5,
        "term": "for loop",
        "definition": "Repeats code for each item in a sequence.",
        "js_equivalent": "for / for...of",
        "tags": ["python", "loops"],
        "learned": False,
    },
    {
        "id": 6,
        "term": "tuple",
        "definition": "An ordered collection that cannot be changed.",
        "js_equivalent": "Object.freeze(array)",
        "tags": ["python", "data-structures"],
        "learned": False,
    },
]

@app.get("/") 
def root():
    return {"message": "Learning Notebook API is running"}

@app.get("/terms")
def get_terms():
    return notes