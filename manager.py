from storage import load_data, save_data

def save_password(site, password):
    data = load_data()
    data[site] = password
    save_data(data)
    print("Password saved!")

def get_password(site):
    data = load_data()

    if site in data:
        print("Password:", data[site])
    else:
        print("No password found.")
        # NEW FUNCTION
def view_all():
    data = load_data()

    if not data:
        print("No saved websites.")
    else:
        print("\nSaved Websites:")
        for site in data:
            print("-", site)
def delete_password(site):
    data = load_data()

    if site in data:
        del data[site]
        save_data(data)
        print("Password deleted.")
    else:
        print("Website not found.")