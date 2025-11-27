import requests
def fetch_and_display_users(num_users):
    try:
        users = requests.get("https://jsonplaceholder.typicode.com/users").json()
        for i in range(min(num_users, len(users))):
            user = users[i]
            name = user.get("name", "N/A")
            email = user.get("email", "N/A")
            city = user.get("address", {}).get("city", "N/A")
            print(f"Name: {name}, Email: {email}, City: {city}")
        if num_users > len(users):
            print("No more users available.")
    except requests.exceptions.RequestException as e:
        print("Network error:", e)
    except Exception as e:
        print("Unexpected error:", e)
