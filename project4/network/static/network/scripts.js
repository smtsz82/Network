function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
// Pagination funcionality

document.addEventListener("DOMContentLoaded", function(){
    // Paginator page number eventlisteners
    pages = document.querySelectorAll(".page_num");
    pages.forEach(page => {
        page.onclick = function() {
            this.dataset.active = "yes";
            change_color();
            console.log("Kilklem se ", this.dataset.page_num)
        }
    })
    // Get all edit fields and give them event listeners
    edit_pages = document.querySelectorAll(".edit");
    edit_pages.forEach(edit => {
        edit.onclick = function() {
            if (this.dataset.is_edited == "no"){
                edit_info = this;
                this.dataset.is_edited = "yes";
                console.log(this.dataset.post_id);
                post_content = document.querySelector(`#p${this.dataset.post_id}`).querySelector(".post_content_container");
                post_text_content = post_content.innerHTML;
                post_content.innerHTML = `<textarea cols="50" rows="5">${post_text_content}</textarea>`;

                // Create cancel button
                cancel_button = document.createElement("button");
                cancel_button.className = "btn btn-primary small";
                cancel_button.innerHTML = "Cancel";

                // Create edit button
                edit_button = document.createElement("button");
                edit_button.className = "btn btn-primary small";
                edit_button.innerHTML = "Edit";

                // Cancel/Edit button functionality
                cancel_button.onclick = function() {
                    edit_info.dataset.is_edited = "no";
                    post_content.innerHTML = post_text_content;
                }

                edit_button.onclick = function() {
                    // Get text that is in the textarea
                    new_post_content = document.querySelector(`#p${edit_info.dataset.post_id}`).querySelector(".post_content_container").querySelector("textarea").value;
                    // Send a request to update post content
                    const csrftoken = getCookie('csrftoken');
                    fetch(`http://127.0.0.1:8000/network/edit_post/${edit_info.dataset.post_id}`, {
                        method: 'PUT',
                        headers: { "X-CSRFToken": csrftoken },
                        body: JSON.stringify({
                            new_content: new_post_content
                        })
                    })
                    .then(response => response.json())
                    .then(result => {
                        console.log(result)
                        // If everything went right display new post contnent
                        if(result.message == "success"){
                            edit_info.dataset.is_edited = "no";
                            post_content.innerHTML = new_post_content;
                        }
                    })
                }
                // Add edit/cancel button to the dom
                post_content.append(cancel_button, edit_button);
            }

        }
    })
    change_color();
})

function change_color(){
    document.querySelectorAll(".page_num").forEach(page => {

        if (page.dataset.active == "yes"){
            page.style.backgroundColor = "#007bff";
            page.style.color = "#ffffff";
        }
        else{
            page.style.backgroundColor = "white";
            page.style.color = "#007bff";
        }
    })
}