document.addEventListener("DOMContentLoaded", function () {
  var overlay = document.createElement("div");
  overlay.id = "img-lightbox";
  overlay.innerHTML = '<figure><img src="" alt=""><figcaption></figcaption></figure>';
  document.body.appendChild(overlay);

  var overlayImg = overlay.querySelector("img");
  var overlayCaption = overlay.querySelector("figcaption");

  document.addEventListener("click", function (e) {
    var img = e.target.closest(".document img, .rst-content img");
    if (!img || img.closest("#img-lightbox") || img.classList.contains("px-intro-logo")) return;
    // Leave images that sit inside a real link (e.g. partner logos) to follow the link,
    // and skip the decorative advISO cube in the guide series panel
    if (img.closest("a:not(.image-reference)") || img.closest(".asp")) return;
    e.preventDefault();
    e.stopPropagation();
    var link = img.closest("a.image-reference");
    overlayImg.src = link ? link.href : img.src;
    overlayImg.alt = img.alt;
    var fig = img.closest("figure, .figure");
    var cap = fig ? fig.querySelector("figcaption, .caption") : null;
    overlayCaption.innerHTML = cap ? cap.innerHTML : "";
    overlayCaption.style.display = cap ? "" : "none";
    overlay.classList.add("active");
  }, true);

  overlay.addEventListener("click", function () {
    overlay.classList.remove("active");
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") overlay.classList.remove("active");
  });
});
