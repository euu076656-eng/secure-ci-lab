
from auth import check_login


def test_valid_login():
    assert check_login("admin", "SuperSecretPassword123") == "Access Granted"


def test_invalid_password():
    assert check_login("admin", "wrongpassword") == "Access Denied"


def test_invalid_username():
    assert check_login("user", "Admin123!") == "Access Denied"


def test_sql_injection_attempt():
    malicious_input = "' OR '1'='1"
    assert check_login(malicious_input, malicious_input) == "Access Denied"
