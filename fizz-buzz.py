list_length = 100

list = list(range(list_length))

for val in(list):
    if val % 3 ==0 and val % 5 == 0:
        print("fizzbuzz")
    elif val % 3 == 0:
        print("fizz")
    elif val % 5 == 0:
        print("buzz")
    else:
        print(val)
