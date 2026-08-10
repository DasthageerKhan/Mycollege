def fruits():
    yield "Apple"
    yield "Orange"
    yield "grape"
    yield "banana"
    yield "mango"

g=fruits()
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))