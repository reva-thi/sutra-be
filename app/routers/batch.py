from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.deps import get_db
from app.models.batches import Batch
from app.schemas.batch import BatchCreate, BatchUpdate, BatchResponse
router = APIRouter(
    prefix="/batch",
    tags=["Batch"]
)

@router.post(
    "/create",
    response_model=BatchResponse,
    status_code=status.HTTP_201_CREATED
)
def create_batch(
    batch: BatchCreate,
    db: Session = Depends(get_db)
):
    # check duplicate batch name
    existing_batch = db.query(Batch).filter(
        Batch.name == batch.name
    ).first()

    if existing_batch:
        raise HTTPException(
            status_code=400,
            detail="Batch already exists"
        )

    new_batch = Batch(
        name=batch.name,
        center_id=batch.center_id,
        class_type_id=batch.class_type_id,
        class_days_id=batch.class_days_id,
        start_time=batch.start_time,
        end_time=batch.end_time
    )

    db.add(new_batch)
    db.commit()
    db.refresh(new_batch)

    return new_batch

@router.get(
    "/list",
    response_model=list[BatchResponse]
)
def get_batches(db: Session = Depends(get_db)):
    batches = db.query(Batch).all()
    return batches


@router.delete(
    "/delete/{batch_id}",
    status_code=status.HTTP_200_OK
)
def delete_batch(
    batch_id: int,
    db: Session = Depends(get_db)
):
    batch = db.query(Batch).filter(
        Batch.id == batch_id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=404,
            detail="Batch not found"
        )

    db.delete(batch)
    db.commit()

    return {"message": "Batch deleted successfully"}

@router.put(
    "/update/{batch_id}",
    response_model=BatchResponse
)
def update_batch(
    batch_id: int,
    batch: BatchUpdate,
    db: Session = Depends(get_db)
):
    db_batch = db.query(Batch).filter(
        Batch.id == batch_id
    ).first()

    if not db_batch:
        raise HTTPException(
            status_code=404,
            detail="Batch not found"
        )

    # check duplicate name (optional but recommended)
    existing = db.query(Batch).filter(
        Batch.name == batch.name,
        Batch.id != batch_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Batch name already exists"
        )

    # update fields
    db_batch.name = batch.name
    db_batch.center_id = batch.center_id
    db_batch.start_time = batch.start_time
    db_batch.end_time = batch.end_time

    db.commit()
    db.refresh(db_batch)

    return db_batch
