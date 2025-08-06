def initialize_users():
    """Initialize the user database with some default users."""
    users = {
        "user1": "password1",
        "user2": "password2",
        "user3": "password3"
    }
    return users


def add_user(users, username, password):
    """
    Add a new user to the database.
    
    Args:
        users (dict): Dictionary containing username:password pairs
        username (str): Username for the new user
        password (str): Password for the new user
    
    Returns:
        str: Message indicating success or failure
    """
    if username in users:
        return "Pengguna dengan username ini sudah terdaftar."
    
    users[username] = password
    return f"Pengguna baru {username} berhasil ditambahkan."