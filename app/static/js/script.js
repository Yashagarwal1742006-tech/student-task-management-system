
const taskForm = document.getElementById("taskForm");
const taskTitle = document.getElementById("taskTitle");
const formError = document.getElementById("formError");

taskForm.addEventListener("submit", function(event) {

    const title = taskTitle.value.trim();

    if (title === "") {
        event.preventDefault();
        formError.textContent = "Please enter a task title.";
        taskTitle.focus();
        return;
    }

    if (title.length < 3) {
        event.preventDefault();
        formError.textContent = "Task title must contain at least 3 characters.";
        taskTitle.focus();
        return;
    }

    formError.textContent = "";
});

taskTitle.addEventListener("input", function() {
    formError.textContent = "";
});
