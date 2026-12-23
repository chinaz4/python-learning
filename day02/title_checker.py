title = input("Please enter the title: ")
monthly_visits = int(input("Please enter the number of monthly visits: "))
title_length = len(title)

title_good = True

if title_length < 30:
    title_good = False
    print("Title length is too short.")
elif title_length <= 60:
    title_good = True
    print("Title length is good.")
else:
    title_good = False
    print("Title length is too long.")

if monthly_visits > 100 and not title_good:
    print("Fix this first.")
