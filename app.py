# Initialize an empty dictionary to store user profiles
user_profiles = {}

# Function to add a new user profile
def add_user(user_id, name):
    user_profiles[user_id] = name
    print(f"User {name} added successfully.")
    print("Current Dictionary:", user_profiles)


# Function to retrieve a user's name by ID
def get_user(user_id):
    if user_id in user_profiles:
        print(f"User ID {user_id}: {user_profiles[user_id]}")
    else:
        print(f"User ID {user_id} not found.")


# Function to update an existing user's name
def update_user(user_id, new_name):
    if user_id in user_profiles:
        old_name = user_profiles[user_id]
        user_profiles[user_id] = new_name
        print(f"User ID {user_id} updated from {old_name} to {new_name}.")
    else:
        print(f"User ID {user_id} not found.")
    print("Current Dictionary:", user_profiles)


# Function to remove a user profile by ID
def remove_user(user_id):
    if user_id in user_profiles:
        removed_name = user_profiles.pop(user_id)
        print(f"User {removed_name} removed successfully.")
    else:
        print(f"User ID {user_id} not found.")
    print("Current Dictionary:", user_profiles)


# -------------------------
# Testing the Functions
# -------------------------

print("Initial Dictionary:")
print(user_profiles)

# Add users
print("\nAdding Users:")
add_user(101, "John")
add_user(102, "Alice")
add_user(103, "Bob")

# Retrieve users
print("\nRetrieving Users:")
get_user(102)
get_user(104)  # ID not found

# Update user
print("\nUpdating User:")
update_user(103, "Robert")
update_user(105, "David")  # ID not found

# Remove user
print("\nRemoving User:")
remove_user(101)
remove_user(106)  # ID not found