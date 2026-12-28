titles = []
title = input("Enter a title (or done to exit): ").strip().lower()

while title != "done":
    titles.append(title)
    title = input("Enter a title (or done to exit): ").strip().lower()

seen = []
duplicates = []

for title in titles:
    if title not in seen:
        seen.append(title)
    elif title not in duplicates:
        duplicates.append(title)

print(f"{len(titles)} titles, {len(seen)} unique")

if len(duplicates) == 0:
    print("No duplicates found")
else:
    print("Duplicates:")
    for title in duplicates:
        print(title)