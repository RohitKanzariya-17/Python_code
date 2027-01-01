def outer():

    def inner():
        return "Hello Python"

    message = inner()

    return message


result = outer()

print(result)