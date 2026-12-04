from flask import Blueprint, request, render_template, redirect, url_for, flash, current_app
from extension import cache, db
from app.models.user import Course, Section
from sqlalchemy.orm import selectinload

import cloudinary
import cloudinary.uploader

main = Blueprint("main", __name__)


@main.route("/courses", methods=["GET"])
def get_courses():
    page = request.args.get("page", 1, type=int)

    courses = (
    Course.query
    .order_by(Course.created_at.desc())
    .paginate(
        page=page,
        per_page=9,
        error_out=False
    ))

    return render_template("courses.html", courses=courses)


@main.route("/course/<course_id>", methods=["GET"])
def get_one_course(course_id):
    
    course = (
        Course.query
        .options(selectinload(Course.sections))
        .filter_by(id=course_id)
        .first_or_404()
    )
    
    sections = course.sections
    return render_template("course.html", course=course, sections=sections)


@main.route("/course/new", methods=["GET", "POST"])
def create_course():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        image = request.files.get("image")

        if not title or not description or not image or not image.filename:
            flash("All fields are required.")
            return redirect(url_for("main.get_courses"))

        upload_result = None

        try:

            # 1. Upload image to Cloudinary
            upload_result = cloudinary.uploader.upload(
                image,
                resource_type="auto"
            )

            # 2. Extract Cloudinary information
            image_url = upload_result["secure_url"]
            public_id = upload_result["public_id"]

            # 3. Create database object
            new_course = Course(
                title=title,
                description=description,
                image_url=image_url,
                public_id=public_id
            )

            # 4. Save to database
            db.session.add(new_course)
            db.session.commit()

            flash("Course created successfully!")

        except Exception as e:

            db.session.rollback()

            # Clean up uploaded image if database save failed
            if upload_result:
                try:
                    cloudinary.uploader.destroy(
                        upload_result["public_id"]
                    )
                except Exception as cleanup_error:
                    print(f"Cloudinary cleanup error: {cleanup_error}")

            print(f"Error adding course: {str(e)}")
            flash("Failed to create course.")
            
        return redirect(url_for("main.get_courses"))
    return redirect(url_for("main.get_courses"))


@main.route("/course/delete/<course_id>", methods=["POST"])
def delete_course(course_id):
    course = Course.query.get_or_404(course_id)
    
    public_id = course.public_id
    
    if not course:
        print("Course does not exist")
        return redirect(url_for('main.get_courses'))
    
    try:
        db.session.delete(course)
        db.session.commit()
        print("Successfully Delete")
    except:
        print("Internal server Error")
        
    if public_id:
        try:
            cloudinary.uploader.destroy(course.public_id)
        except Exception:
            current_app.logger.exception(
                "Failed to delete Cloudinary image: %s", public_id
            )
    return redirect(url_for('main.get_courses'))


@main.route("/course/update/<course_id>", methods=["GET", "POST"])
def update_course(course_id):
    course = Course.query.get_or_404(course_id)
    
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        image = request.files.get("image")
        
        
        if not course:
            print("Course does not exist")
            return redirect(url_for('main.get_courses'))
        
        try:
            
            if image and image.filename:
                
                # New image
                result = cloudinary.uploader.upload(
                    image,
                    resource_type="auto"
                )
            
                new_image_url = result["secure_url"]
                new_public_id = result["public_id"]
            
                
                old_public_id = course.public_id
                
                course.image_url = new_image_url
                course.public_id = new_public_id

            # Update field
            course.title = title
            course.description = description
            db.session.commit()
            
            if new_image_url and old_public_id:
                cloudinary.uploader.destroy(
                    old_public_id
                )
            
            print("Successfully updated course")
        except Exception as e:
            print(f"Error update course {str(e)}")
            
        return redirect(url_for('main.get_courses'))
    return redirect(url_for("main.get_courses"))

# Course Creation Done ==> 

# <-== ==-> Section

@main.route("/course/<course_id>/section/new", methods=["POST"])
def create_section(course_id):
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        
        if not title:
            return redirect(url_for("main.get_one_course", course_id=course_id))
        
        try:
            new_section = Section(
                title=title,
                course_id=course_id
            )
            db.session.add(new_section)
            db.session.commit()
            print("Succussfully added new section to")
            return redirect(url_for("main.get_one_course", course_id=course_id))
        except Exception as e:
            db.session.rollback()
            print(f"Error adding section {str(e)}")

    return redirect(url_for("main.get_one_course", course_id=course_id))



@main.route("/course/section/delete/<section_id>", methods=["POST"])
def delete_section(section_id):
    section = Section.query.get_or_404(section_id)
    course_id = section.course_id
    
    if not section:
        return redirect(url_for('main.get_one_course'))
    
    try:
        db.session.delete(section)
        db.session.commit()
        print("Successfully deleted")
    
    except Exception as e:
        print(f"Error uploading {str(e)}")
        return redirect(url_for('main.get_one_course', course_id=course_id))
        
    return redirect(url_for("main.get_one_course", course_id=course_id))



@main.route(
    "course/section/update/<section_id>",
    methods=["POST"]
)
def update_section(section_id):
    section = Section.query.get_or_404(section_id)
    title = request.form.get("title").strip()    
    course_id = section.course_id
    
    if not section:
        print("Section does not Exist")
        return redirect(url_for('main.get_one_course', course_id=course_id))
    
    if request.method == "POST":
        try:
            section.title = title
            db.session.commit()
            print("Succussfully updated new section to")
            return redirect(url_for("main.get_one_course", course_id=course_id))
        except Exception as e:
            db.session.rollback()
            current_app.logger.exception("Failed to update section")
            print(f"Error adding section {str(e)}")

    return redirect(url_for("main.get_one_course", course_id=course_id))
