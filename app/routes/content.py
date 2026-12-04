from .main import main
from flask import render_template, redirect, url_for, request, flash
from app.models.user import Course, Section, Content

from extension import db
import cloudinary
import cloudinary.uploader


@main.route("/")
def index():
    return "Home"


@main.route('/course/<course_id>/section/<section_id>', methods=['GET'])
def get_content(course_id, section_id):
    course = Course.query.get_or_404(course_id)
    section = Section.query.get_or_404(section_id)
    
    sections = course.sections

    contents = Content.query.filter_by(section_id=section_id).order_by(Content.number.asc()).all()

    
    # You MUST pass 'course' and 'sections' so course.html can render!
    return render_template(
        'contents.html', 
        course=course,
        sections=sections,
        section=section,
        contents=contents
    )

@main.route("/content/create/<section_id>", methods=["POST"])
def create_content(section_id):

    # 1. Verify that the section exists
    section = db.session.get(Section, section_id)

    if not section:
        flash("Section not found.", "error")
        return redirect(request.referrer or "/")

    # 3. Collect form data
    title = request.form.get("title", "").strip()
    high_light = request.form.get("high_light", "").strip()
    objective = request.form.get("objective", "").strip()
    description = request.form.get("description", "").strip()

    icon = request.form.get("icon", "").strip()
    icon_text = request.form.get("icon_text", "").strip()

    # 4. Validate required fields
    if not title or not icon or not icon_text:
        flash("Please complete all required fields.", "error")
        return redirect(request.referrer or "/")

    # 5. Validate content number
    try:
        number = int(request.form.get("number", ""))
        if number < 1:
            raise ValueError
    except (ValueError, TypeError):
        flash("Please provide a valid content number.", "error")
        return redirect(request.referrer or "/")

    # 6. Handle optional image upload
    image_url = None
    public_id = None

    image = request.files.get("image")

    if image and image.filename:
        try:
            result = cloudinary.uploader.upload(
                image,
                resource_type="auto"
            )

            image_url = result.get("secure_url")
            public_id = result.get("public_id")

        except Exception:
            flash("Image upload failed. Please try again.", "error")
            return redirect(request.referrer or "/")

    # 7. Create Content object
    content = Content(
        section_id=section.id,
        title=title,
        high_light=high_light or None,
        objective=objective or None,
        description=description or None,
        icon=icon,
        icon_text=icon_text,
        number=number,
        image_url=image_url,
        public_id=public_id
    )

    # 8. Save to database
    try:
        
        db.session.add(content)
        db.session.commit()
        flash("Content created successfully!", "success")

    except Exception:
        db.session.rollback()

        flash("Unable to save content.", "error")
        raise

    # 9. Redirect back to the section
    return redirect(request.referrer or "/")


@main.route("/content/update/<content_id>", methods=["POST"])
def update_content(content_id):

    content = db.session.get(Content, content_id)

    if not content:
        flash("Content not found.", "error")
        return redirect(request.referrer or "/")

    # 1. Update text fields
    content.title = request.form.get("title", "").strip()
    content.high_light = request.form.get("high_light", "").strip() or None
    content.objective = request.form.get("objective", "").strip() or None
    content.description = request.form.get("description", "").strip() or None
    content.icon = request.form.get("icon", "").strip()
    content.icon_text = request.form.get("icon_text", "").strip()

    # 2. Validate number
    try:
        number = int(request.form.get("number", ""))
        if number < 1:
            raise ValueError
        content.number = number
    except (ValueError, TypeError):
        flash("Please enter a valid content number.", "error")
        return redirect(request.referrer or "/")

    # 3. Validate required fields
    if not content.title or not content.icon or not content.icon_text:
        flash("Please complete all required fields.", "error")
        return redirect(request.referrer or "/")

    # 4. Upload a replacement image only if one was selected
    image = request.files.get("image")

    if image and image.filename:
        try:
            result = cloudinary.uploader.upload(
                image,
                resource_type="auto"
            )
            
            new_image_url = result["secure_url"]
            new_public_id = result["public_id"]

            old_public_id = content.public_id
            
            cloudinary.uploader.destroy(
                content.public_id
            )


            content.image_url = new_image_url
            content.public_id = new_public_id

        except Exception:
            db.session.rollback()
            
            flash("Image upload failed. Your content was not updated.", "error")
            return redirect(request.referrer or "/")
    # 5. Save changes
    try:
        db.session.commit()
        
        if new_image_url and old_public_id:
                cloudinary.uploader.destroy(
                    old_public_id
                )    
        flash("Content updated successfully!", "success")

    except Exception:
        db.session.rollback()
        flash("Unable to update content.", "error")

    return redirect(request.referrer or "/")



@main.route("/content/delete/<content_id>", methods=["POST"])
def delete_content(content_id):

    # 1. Find the content
    content = db.session.get(Content, content_id)

    if not content:
        flash("Content not found.", "error")
        return redirect(request.referrer or "/")

    # 2. Save Cloudinary public ID before deleting the record
    public_id = content.public_id

    try:
        # 3. Delete content from database
        db.session.delete(content)
        db.session.commit()

        flash("Content deleted successfully!", "success")

    except Exception:
        db.session.rollback()
        flash("Unable to delete content.", "error")
        return redirect(request.referrer or "/")

    # 4. Delete associated Cloudinary image
    if public_id:
        try:
            result = cloudinary.uploader.destroy(public_id)
            print("Deleted cloud photo")
        except Exception:
            print("Error deleting cloud photo")
    return redirect(request.referrer or "/")
