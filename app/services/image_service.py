import cloudinary.uploader

def upload_image(file):

    result = cloudinary.uploader.upload(
        file,
        resource_type="image"
    )

    return {
        "image_url": result["secure_url"],
        "public_id": result["public_id"]
    }


def delete_image(public_id):

    if not public_id:
        return

    return cloudinary.uploader.destroy(public_id)