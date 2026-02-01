from github_api import get_user_profile
from utils import print_line

def main():
    print_line()
    username = input("Enter GitHub username: ").strip()
    print_line()

    data = get_user_profile(username)

    if not data:
        print("❌ User not found!")
        return

    print(f"Name       : {data.get('name')}")
    print(f"Username   : {data.get('login')}")
    print(f"Bio        : {data.get('bio')}")
    print(f"Repos      : {data.get('public_repos')}")
    print(f"Followers  : {data.get('followers')}")
    print(f"Following  : {data.get('following')}")
    print(f"Profile URL: {data.get('html_url')}")

    print_line()

if __name__ == "__main__":
    main()
