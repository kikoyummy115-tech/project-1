document.addEventListener("DOMContentLoaded", () => {
  const editors = document.querySelectorAll("[data-content-editor]");

  editors.forEach((editor) => {
    const form = editor.querySelector("[data-content-form]");

    if (!form) return;

    // Get an input field inside this specific editor
    const getField = (name) => form.querySelector(`[data-field="${name}"]`);

    // Get a preview element inside this specific editor
    const getPreview = (name) =>
      editor.querySelector(`[data-preview="${name}"]`);

    // Update text safely
    const updateText = (name, value, fallback = "") => {
      const preview = getPreview(name);

      if (!preview) return;

      preview.textContent = value.trim() || fallback;
    };

    // Update highlight
    const updateHighlight = () => {
      const field = getField("high_light");

      updateText("high_light", field?.value || "", "In One Picture");
    };

    // Update icon
    const updateIcon = () => {
      const field = getField("icon");
      const preview = getPreview("icon");

      if (field && preview) {
        preview.textContent = field.value;
      }
    };

    // Update title
    const updateTitle = () => {
      const field = getField("title");

      updateText("title", field?.value || "", "Content Title");
    };

    // Update objective
    const updateObjective = () => {
      const field = getField("objective");
      const preview = getPreview("objective");
      const container = editor.querySelector(
        '[data-preview-container="objective"]',
      );

      if (!field || !preview || !container) return;

      const value = field.value.trim();

      preview.textContent = value;
      container.hidden = !value;
    };

    // Update description
    const updateDescription = () => {
      const field = getField("description");
      const preview = getPreview("description");

      if (!field || !preview) return;

      const value = field.value.trim();

      preview.textContent = value;
      preview.hidden = !value;
    };

    // Image preview
    let currentObjectUrl = null;

    const updateImage = () => {
      const field = getField("image");
      const preview = getPreview("image");

      if (!field || !preview) return;

      const file = field.files?.[0];

      // No new image selected: keep the current image
      if (!file) return;

      // Only allow image files in the preview
      if (!file.type.startsWith("image/")) {
        field.value = "";
        return;
      }

      // Clean up the previous temporary image URL
      if (currentObjectUrl) {
        URL.revokeObjectURL(currentObjectUrl);
      }

      currentObjectUrl = URL.createObjectURL(file);
      preview.src = currentObjectUrl;
    };

    // Listen for typing and selection changes
    form.addEventListener("input", (event) => {
      const field = event.target.dataset.field;

      switch (field) {
        case "high_light":
          updateHighlight();
          break;

        case "title":
          updateTitle();
          break;

        case "objective":
          updateObjective();
          break;

        case "description":
          updateDescription();
          break;
      }
    });

    form.addEventListener("change", (event) => {
      const field = event.target.dataset.field;

      switch (field) {
        case "icon":
          updateIcon();
          break;

        case "image":
          updateImage();
          break;
      }
    });

    // Release temporary image URL when the page is closed
    window.addEventListener("pagehide", () => {
      if (currentObjectUrl) {
        URL.revokeObjectURL(currentObjectUrl);
        currentObjectUrl = null;
      }
    });
  });
});

// High-Light-JS
