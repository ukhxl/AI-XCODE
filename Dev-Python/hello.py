num_bottles = 10
while num_bottles > 0:
    print(f"{num_bottles} green bottles hanging on the wall,")
    print("And if 1 green bottle should accidentally fall...")
    answer = input(f"How many green bottles will be hanging on the wall? ")
    if answer == str(num_bottles - 1):
        num_bottles -= 1
        print(f"There will be {num_bottles} green bottles hanging on the wall.\n")
    else:
        print("No, try again.")
print("There are no more green bottles hanging on the wall.")
