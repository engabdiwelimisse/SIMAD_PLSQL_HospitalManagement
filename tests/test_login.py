from services.auth_service import AuthService

result = AuthService.login(
    "admin1",
    "hashed_admin123"
)

print(result)