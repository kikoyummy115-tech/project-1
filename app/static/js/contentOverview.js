document.addEventListener("DOMContentLoaded", () => {
  // ==========================================
  // 1. STICKY NAVIGATION
  // ==========================================
  const stickyNav = document.getElementById("sticky-tabs");
  const links = document.querySelectorAll('#sticky-tabs a[href^="#"]');

  links.forEach((link) => {
    link.addEventListener("click", function (e) {
      const targetId = this.getAttribute("href");

      if (!targetId || targetId === "#" || !stickyNav) return;

      const targetElement = document.getElementById(targetId.slice(1));

      if (!targetElement) return;

      e.preventDefault();

      const navTop = stickyNav.getBoundingClientRect().top;
      const navHeight = stickyNav.offsetHeight;
      const extraGap = 16;

      const elementPosition = targetElement.getBoundingClientRect().top;

      const offsetPosition =
        elementPosition + window.scrollY - (navTop + navHeight + extraGap);

      window.scrollTo({
        top: offsetPosition,
        behavior: "smooth",
      });

      history.pushState(null, "", targetId);
    });
  });

  // ==========================================
  // 2. FORM ELEMENTS
  // ==========================================

  const highLightInput = document.getElementById("input-highLight");
  const iconInput = document.getElementById("input-icon");
  const iconTextInput = document.getElementById("input-icon-text");
  const numberInput = document.getElementById("input-number");

  const titleInput = document.getElementById("input-title");
  const objInput = document.getElementById("input-objective");
  const descInput = document.getElementById("input-description");
  const imageInput = document.getElementById("input-image");

  // ==========================================
  // 3. PREVIEW ELEMENTS
  // ==========================================

  const previewHighLight = document.getElementById("preview-highLight");
  const previewHighLightText = document.getElementById(
    "preview-highLight-text",
  );

  const previewTabIcon = document.getElementById("preview-tab-icon");
  const previewCardIcon = document.getElementById("preview-card-icon");

  const previewIconText = document.getElementById("preview-icon-text");
  const previewNumber = document.getElementById("preview-number");

  const previewTitle = document.getElementById("preview-title");
  const previewObj = document.getElementById("preview-objective");
  const previewDesc = document.getElementById("preview-description");
  const previewImage = document.getElementById("preview-image");

  // Stop if this page does not contain the content form
  if (!titleInput) return;

  // ==========================================
  // 4. ICON PREVIEW
  // ==========================================

  iconInput?.addEventListener("change", (e) => {
    const selectedIcon = e.target.value || "flag";

    if (previewTabIcon) {
      previewTabIcon.textContent = selectedIcon;
    }

    if (previewCardIcon) {
      previewCardIcon.textContent = selectedIcon;
    }
  });

  // ==========================================
  // 5. TAB LABEL PREVIEW
  // ==========================================

  function updateHighlight() {
    const highlightValue = highLightInput?.value.trim() || "";
    const iconTextValue = iconTextInput?.value.trim() || "";

    if (previewHighLightText) {
      previewHighLightText.textContent =
        highlightValue || iconTextValue || "In One Picture";
    }
  }

  iconTextInput?.addEventListener("input", () => {
    if (previewIconText) {
      previewIconText.textContent = iconTextInput.value.trim() || "Goal";
    }

    updateHighlight();
  });

  // ==========================================
  // 6. HIGHLIGHT BADGE PREVIEW
  // ==========================================

  highLightInput?.addEventListener("input", () => {
    updateHighlight();

    previewHighLight?.classList.toggle(
      "text-base-content/50",
      !highLightInput.value.trim(),
    );
  });

  // ==========================================
  // 7. CONTENT NUMBER PREVIEW
  // ==========================================

  numberInput?.addEventListener("input", () => {
    if (previewNumber) {
      previewNumber.textContent = numberInput.value.trim() || "1";
    }
  });

  // ==========================================
  // 8. TITLE PREVIEW
  // ==========================================

  titleInput.addEventListener("input", () => {
    const value = titleInput.value.trim();

    if (previewTitle) {
      previewTitle.textContent = value || "Content Title";

      previewTitle.classList.toggle("text-base-content/50", !value);
    }
  });

  // ==========================================
  // 9. OBJECTIVE PREVIEW
  // ==========================================

  objInput?.addEventListener("input", () => {
    const value = objInput.value.trim();

    if (previewObj) {
      previewObj.textContent =
        value || "Your learning objective will appear here...";

      previewObj.classList.toggle("text-base-content/50", !value);
    }
  });

  // ==========================================
  // 10. DESCRIPTION PREVIEW
  // ==========================================

  descInput?.addEventListener("input", () => {
    const value = descInput.value.trim();

    if (previewDesc) {
      previewDesc.textContent =
        value || "Your content description will appear here as you type...";

      previewDesc.classList.toggle("text-base-content/50", !value);
    }
  });

  // ==========================================
  // 11. IMAGE PREVIEW
  // ==========================================

  if (imageInput && previewImage) {
    const defaultImageSrc = previewImage.src;
    let currentImageUrl = null;

    imageInput.addEventListener("change", (e) => {
      const file = e.target.files?.[0];

      if (currentImageUrl) {
        URL.revokeObjectURL(currentImageUrl);
        currentImageUrl = null;
      }

      if (file) {
        if (!file.type.startsWith("image/")) {
          alert("Please select a valid image.");

          imageInput.value = "";
          previewImage.src = defaultImageSrc;
          return;
        }

        currentImageUrl = URL.createObjectURL(file);
        previewImage.src = currentImageUrl;
      } else {
        previewImage.src = defaultImageSrc;
      }
    });

    window.addEventListener("beforeunload", () => {
      if (currentImageUrl) {
        URL.revokeObjectURL(currentImageUrl);
      }
    });
  }
});
