number = input("Enter a number : ")

for n in number:
    for i in range(1,16):
        answer = int(n) * i
        print(f"{n} x {i} = {answer}")