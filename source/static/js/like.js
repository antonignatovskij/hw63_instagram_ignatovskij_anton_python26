function updateIcon(button) {
    const icon = button.querySelector("i");

    if (button.dataset.liked === "true") {
        icon.classList.remove("bi-hand-thumbs-up");
        icon.classList.add("bi-hand-thumbs-up-fill");
    } else {
        icon.classList.remove("bi-hand-thumbs-up-fill");
        icon.classList.add("bi-hand-thumbs-up");
    }
}

function onClick(event) {
    event.preventDefault();

    const button = event.currentTarget;
    const isLiked = button.dataset.liked === "true";

    const csrfToken = document.querySelector('[name="csrfmiddlewaretoken"]').value;
    const xhr = new XMLHttpRequest();
    xhr.open(isLiked ? "DELETE" : "POST", button.dataset.url);
    xhr.setRequestHeader("X-CSRFToken", csrfToken);
    xhr.responseType = "json";

    xhr.onload = function () {
        if (xhr.status === 200 && xhr.response) {
            const likeCount = button.querySelector(".like-count");
            likeCount.textContent = xhr.response.likes_counter;
            button.dataset.liked = String(!isLiked);
            button.setAttribute("aria-pressed", button.dataset.liked);
            updateIcon(button);
        }
    };

    button.disabled = true;
    xhr.onloadend = function () {
        button.disabled = false;
    };
    xhr.send();
}

for (const button of document.querySelectorAll(".button_press")) {
    button.addEventListener("click", onClick);
}
