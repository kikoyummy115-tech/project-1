document.addEventListener("DOMContentLoaded", () => {
  const titleInput = document.getElementById("input-title");
  const descInput = document.getElementById("input-description");
  const imageInput = document.getElementById("input-image");

  const previewTitle = document.getElementById("preview-title");
  const previewDesc = document.getElementById("preview-description");
  const previewImage = document.getElementById("preview-image");
  const defaultImageSrc = previewImage.src;

  titleInput.addEventListener("input", (e) => {
    const val = e.target.value.trim();
    previewTitle.textContent = val || "Course Title";
    previewTitle.classList.toggle("text-base-content/50", !val);
  });

  descInput.addEventListener("input", (e) => {
    const val = e.target.value.trim();
    previewDesc.textContent =
      val || "Your course description will appear here as you type...";
    previewDesc.classList.toggle("text-base-content/50", !val);
  });

  imageInput.addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (file) {
      previewImage.src = URL.createObjectURL(file);
    } else {
      previewImage.src = defaultImageSrc;
    }
  });
});

// const defaultImageSrc = "./../image/no-image.png";

// const modalToggle = document.getElementById("my_modal_6");
// const form = document.querySelector("form");

// modalToggle.addEventListener("change", (e) => {
//   if (!e.target.checked) {
//     form.reset();
//     previewTitle.textContent = "Course Title";
//     previewTitle.classList.add("text-base-content/50");
//     previewDesc.textContent =
//       "Your course description will appear here as you type...";
//     previewDesc.classList.add("text-base-content/50");
//     previewImage.src = defaultImageSrc;
//   }
// });
