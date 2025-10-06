# password_manager.py
from key_utils import get_fernet
from storage import load_passwords, save_passwords

fernet = get_fernet()

def add_password(site, username, password):
    passwords = load_passwords()
    passwords[site] = {
        "username": username,
        "password": fernet.encrypt(password.encode()).decode()
    }
    save_passwords(passwords)
    print(f"✅ Saved password for '{site}'")

def view_passwords():
    passwords = load_passwords()
    if not passwords:
        print("⚠️  No passwords stored.")
        return
    for site, details in passwords.items():
        try:
            pwd = fernet.decrypt(details["password"].encode()).decode()
        except Exception:
            pwd = "<decryption error>"
        print(f"\n🌐 {site}\n  Username: {details.get('username')}\n  Password: {pwd}")

def delete_password(site):
    passwords = load_passwords()
    if site in passwords:
        del passwords[site]
        save_passwords(passwords)
        print(f"🗑️  Deleted password for '{site}'")
    else:
        print("⚠️  Site not found.")

def main():
    try:
        while True:
            print("\n===== Password Manager =====")
            print("1. Add Password")
            print("2. View Passwords")
            print("3. Delete Password")
            print("4. Exit")
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                site = input("Enter site name: ").strip()
                username = input("Enter username: ").strip()
                password = input("Enter password: ").strip()
                if site and password:
                    add_password(site, username, password)
                else:
                    print("Site and password are required.")

            elif choice == "2":
                view_passwords()

            elif choice == "3":
                site = input("Enter site name to delete: ").strip()
                delete_password(site)

            elif choice == "4":
                print("👋 Exiting...")
                break

            else:
                print("❌ Invalid choice, try again.")
    except KeyboardInterrupt:
        print("\n👋 Exiting...")

if __name__ == "__main__":
    main()
