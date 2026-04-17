import datetime
import random

# Dummy user database
users = {
    "admin": "admin123",
    "user1": "pass123"
}

# Fake IP and Country generator
def generate_ip():
    return f"192.168.1.{random.randint(1, 255)}"

def generate_country():
    countries = ["India", "USA", "UK", "Germany"]
    return random.choice(countries)

# Login function
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    ip = generate_ip()
    country = generate_country()
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if username in users and users[username] == password:
        print("Login Successful ✅")
    else:
        print("Login Failed ❌")

    # Save log
    log_entry = f"{username} | {ip} | {country} | {time}\n"

    with open("logs/log.txt", "a") as file:
        file.write(log_entry)

    print("Log saved.")

# Run program
if __name__ == "__main__":
    login()