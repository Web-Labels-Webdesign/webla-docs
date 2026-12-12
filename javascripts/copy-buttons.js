(function () {
  "use strict";

  function copyWithSelection(text) {
    var field = document.createElement("textarea");
    field.value = text;
    field.setAttribute("readonly", "");
    field.style.position = "fixed";
    field.style.opacity = "0";
    document.body.appendChild(field);
    field.select();
    var copied = document.execCommand("copy");
    document.body.removeChild(field);
    return copied ? Promise.resolve() : Promise.reject(new Error("copy failed"));
  }

  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).catch(function () {
        return copyWithSelection(text);
      });
    }
    return copyWithSelection(text);
  }

  // One delegated listener, so buttons on pages loaded later work as well.
  document.addEventListener("click", function (event) {
    var button = event.target.closest ? event.target.closest("[data-copy]") : null;
    if (!button) return;

    var label = button.getAttribute("data-label") || button.textContent;
    button.setAttribute("data-label", label);

    function showResult(text) {
      button.textContent = text;
      window.clearTimeout(button.resetTimer);
      button.resetTimer = window.setTimeout(function () {
        button.textContent = label;
      }, 2000);
    }

    copy(button.getAttribute("data-copy")).then(
      function () { showResult(button.getAttribute("data-text-copied")); },
      function () { showResult(button.getAttribute("data-text-failed")); }
    );
  });
})();
