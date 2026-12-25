num_of_title = int(input("Enter number of title: "))
while num_of_title < 1:
    num_of_title = int(input("Enter number of title: "))

short = 0
good = 0
long = 0

for i in range(num_of_title):
    title = input(f"Enter title {i + 1}: ")
    title_length = len(title)
    if title_length < 30:
        short += 1
        print("Title length is too short.")
    elif title_length <= 60:
        good += 1
        print("Title length is good.")
    else:
        long += 1
        print("Title length is too long.")

percentage_good = good / num_of_title * 100
print(f"{short} too short, {good} good, {long} too long, {percentage_good:.1f}% good.")