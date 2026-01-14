const api = "http://localhost:8000";

function addTask() {
  const token = document.getElementById("token").value;
  const task = document.getElementById("task").value;

  fetch(api + "/tasks", {
    method: "POST",
    headers: {
      "Authorization": "Bearer " + token,
      "Content-Type": "application/json"
    },
    body: JSON.stringify({title: task})
  });
}
