document.addEventListener("DOMContentLoaded", () => {
  // Find all course update modals on the page
  const modals = document.querySelectorAll(".modal[data-course-id]");

  modals.forEach((modal) => {
    const courseId = modal.getAttribute("data-course-id");

    const titleInput = document.getElementById(`input-title-${courseId}`);
    const descInput = document.getElementById(`input-description-${courseId}`);
    const imageInput = document.getElementById(`input-image-${courseId}`);

    const previewTitle = document.getElementById(`preview-title-${courseId}`);
    const previewDesc = document.getElementById(
      `preview-description-${courseId}`,
    );
    const previewImage = document.getElementById(`preview-image-${courseId}`);

    if (titleInput && previewTitle) {
      titleInput.addEventListener("input", (e) => {
        const val = e.target.value.trim();
        previewTitle.textContent = val || "Course Title";
        previewTitle.classList.toggle("text-base-content/50", !val);
      });
    }

    if (descInput && previewDesc) {
      descInput.addEventListener("input", (e) => {
        const val = e.target.value.trim();
        previewDesc.textContent =
          val || "Your course description will appear here as you type...";
        previewDesc.classList.toggle("text-base-content/50", !val);
      });
    }

    if (imageInput && previewImage) {
      imageInput.addEventListener("change", (e) => {
        const file = e.target.files[0];
        if (file) {
          previewImage.src = URL.createObjectURL(file);
        }
      });
    }
  });
});
