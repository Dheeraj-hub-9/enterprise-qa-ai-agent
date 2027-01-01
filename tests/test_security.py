from app.security import hash_password,verify_password,create_access_token,decode_access_token
def test_password_hash_roundtrip():
    hashed=hash_password("StrongPass123!")
    assert hashed!="StrongPass123!" and verify_password("StrongPass123!",hashed) and not verify_password("wrong",hashed)
def test_jwt_roundtrip():
    token,expires=create_access_token("qa@example.com")
    assert expires>0 and decode_access_token(token)=="qa@example.com"
