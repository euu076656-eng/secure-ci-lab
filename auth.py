
def check_login(username, password):
    # Vulnerability: Hardcoded administrator password
    ADMIN_PASSWORD = "SuperSecretPassword123"

    if username == "admin" and password == ADMIN_PASSWORD:
        return "Access Granted"

    return "Access Denied"
