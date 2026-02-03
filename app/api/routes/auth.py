from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

# For now: a simple hardcoded user (industry would use DB)
FAKE_USER = {"username": "ashik", "password": "pass123"}

@router.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username != FAKE_USER["username"] or form_data.password != FAKE_USER["password"]:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(subject=form_data.username)
    return {"access_token": token, "token_type": "bearer"}
