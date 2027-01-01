x = 10

def outer():

    def inner():
        global x
        x = 50

    inner()


outer()

print(x)