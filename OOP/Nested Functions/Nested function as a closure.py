def outer(name):

    def inner():
        print("Hello", name)

    return inner


greet = outer("Rohit")

greet()