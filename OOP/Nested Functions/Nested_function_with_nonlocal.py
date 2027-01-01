def outer():

    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()

    print("Value of x:", x)


outer()