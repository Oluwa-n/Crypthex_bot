
#creating user 
users_db = {}
"""
creating user entrx if it does not exit 
"""
def create_user(user_id, first_name):
    """
    Create a new user entry if it does not exist
    """
    if user_id not in users_db:
        users_db[user_id]= {
            "first_name": first_name,
            "preferences": {},
            "session": []
        }
        return True
    return False

def get_user(user_id):
    """
    Retrieve user data by user_id
    """
    return users_db.get(user_id)
