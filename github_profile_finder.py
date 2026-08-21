import requests

username = input("Enter GitHub username: ")

url = f"https://api.github.com/users/{username}"

response = requests.get(url)

if response.status_code == 404:
    print(f"No GitHub user found with username '{username}'")
elif response.status_code != 200:
    print(f"Something went wrong (status code: {response.status_code})")
else:
    data=response.json()

    print("Name:", data["name"])
    print("Bio:", data["bio"])
    print("Followers:", data["followers"])
    print("Following:", data["following"])
    print("Public Repos:", data["public_repos"])
    print("Profile URL:", data["html_url"])
