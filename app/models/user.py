from extension import db
import uuid
from datetime import datetime, timezone

class Course(db.Model):
    __tablename__ = "courses"
    id = db.Column(
        db.String(36), 
        primary_key=True, 
        default=lambda: str(uuid.uuid4())
    )
    title = db.Column(db.String(100), nullable=False, index=True)
    image_url = db.Column(db.Text, nullable=True)
    public_id = db.Column(db.Text, nullable=True)
    
    description = db.Column(db.Text, nullable=False)
    
    sections = db.relationship("Section", back_populates="course", cascade="all, delete-orphan")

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

    def __repr__(self):
        return f"<Course {self.title}>"


class Section(db.Model):
    __tablename__ = "sections"
    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    title = db.Column(db.String(100), nullable=False, index=True)
    
    course_id = db.Column(db.String(36), db.ForeignKey("courses.id", ondelete="CASCADE"), nullable=False, index=True)
    course = db.relationship("Course", back_populates="sections")
    
    contents = db.relationship("Content", back_populates="section", cascade="all, delete-orphan")
    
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
    
    def __repr__(self):
        return f"<Section {self.title}>"
    




class Content(db.Model):
    __tablename__ = "contents"
    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    high_light = db.Column(db.String(100), nullable=True)
    title = db.Column(db.String(100), nullable=False, index=True)
    objective = db.Column(db.Text, nullable=True)
    description = db.Column(db.Text, nullable=True)
    
    image_url = db.Column(db.Text, nullable=True)
    public_id = db.Column(db.Text, nullable=True)

    section_id = db.Column(db.String(36), db.ForeignKey('sections.id', ondelete="CASCADE"), nullable=False, index=True)
    section = db.relationship("Section", back_populates="contents")
    
    number = db.Column(db.Integer, nullable=False)
    icon = db.Column(db.String(50), nullable=False)
    icon_text = db.Column(db.String(100), nullable=False)
    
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
    
    
    def __repr__(self):
        return f"<Content {self.title}>"