url = input("Please enter a url: ")
monthly_visits = input("Please enter number of monthly visits: ")
url = url.strip()
url = url.lower()
url = url.rstrip("/")

if not url.startswith("https://"):
    url = url.removeprefix("http://")
    url = "https://" + url

monthly_visits = int(monthly_visits)

print(f"{url} and {monthly_visits:,}")