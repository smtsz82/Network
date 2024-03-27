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
            clear_page_selection();
            this.dataset.active = "yes";
            change_color();
            console.log("Kilklem se ", this.dataset.page_num)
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

function clear_page_selection(){
    document.querySelectorAll(".page_num").forEach(page => {
        page.dataset.active = "no";
    })
}

//function update_page(page_number){
//    // Given page number send request to render with appropriate poststs
//    fetch(`network/render_page/${page_number}`)
//    //.then(response => response.json())
//    //.then(result => {
//     //   console.log(result)
//    //})
//}