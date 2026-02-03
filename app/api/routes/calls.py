from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models.call import Call
from app.api.schemas.call import CallCreate, CallOut
from app.api.deps import get_current_user

router = APIRouter(prefix="/v1/calls", tags=["calls"])

@router.post("", response_model=CallOut, status_code=201)
def create_call(payload: CallCreate, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    call = Call(from_number=payload.from_number, to_number=payload.to_number)
    db.add(call)
    db.commit()
    db.refresh(call)
    return call

@router.get("", response_model=list[CallOut])
def list_calls(db: Session = Depends(get_db)):
    return db.query(Call).order_by(Call.id.desc()).all()
