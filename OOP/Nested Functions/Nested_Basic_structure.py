def outer_function():

    def inner_function():
        print("This is inner function")

    print("This is outer function")

    inner_function()


outer_function()