from extension import db
import uuid
from datetime import datetime, timezone


class Photo(db.Model):
    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    
    title = db.Column(db.String(100), nullable=False)
    image_url = db.Column(db.Text, nullable=True)
    s3_key = db.Column(db.Text, nullable=False)
    
    created_at = db.Column(
        db.DateTime(timezone=True), 
        default=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
    
    updated_at = db.Column(
        db.DateTime(timezone=True), 
        default=lambda: datetime.now(timezone.utc), 
        onupdate=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
        