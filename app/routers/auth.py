from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserCreate,UserLogin,TokenResponse
from app.security import hash_password,verify_password,create_access_token
from app.services.audit import record_event
router=APIRouter(prefix="/auth",tags=["Authentication"])
@router.post("/register",status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate,db: Session=Depends(get_db)):
    email=payload.email.lower()
    if db.query(User).filter(User.email==email).first(): raise HTTPException(status_code=409,detail="Email already registered")
    user=User(email=email,password_hash=hash_password(payload.password)); db.add(user); db.commit(); db.refresh(user)
    record_event(db,"user.registered","Account created",user.id)
    return {"id":user.id,"email":user.email}
@router.post("/login",response_model=TokenResponse)
def login(payload: UserLogin,db: Session=Depends(get_db)):
    user=db.query(User).filter(User.email==payload.email.lower()).first()
    if not user or not verify_password(payload.password,user.password_hash): raise HTTPException(status_code=401,detail="Incorrect email or password")
    token,expires=create_access_token(user.email); record_event(db,"user.login","Successful login",user.id)
    return TokenResponse(access_token=token,expires_in=expires)
