pages = [
    {"url": "/", "title": "Home", "status": 200},
    {"url": "/shop", "title": "Shop", "status": 200},
    {"url": "/old-sale", "title": "Sale", "status": 404},
    {"url": "/about", "title": "Home", "status": 200},
    {"url": "/contact", "title": "", "status": 200},
    {"url": "/blog", "title": "Blog", "status": 500},
]

print("broken pages are ")
for page in pages:
    if int(page["status"]) >= 400:
        print(f"{page['url']} - {page['status']} ")
print("the page with no title is ")
for page in pages:
    if page["title"] == "":
        print(f"{page['url']}")

counts={}
print("the counts are ")
for page in pages:
    counts[page["status"]] = counts.get(page["status"], 0) + 1
print(counts)