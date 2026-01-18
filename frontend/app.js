const API_URL = "http://localhost:8000";
const currentUser = localStorage.getItem("currentUser");

if (!currentUser) {
  window.location.href = "index.html";
}

// Affichage du profil en haut
document.getElementById("currentUser").innerText = currentUser;

/* ----------- HORLOGE ----------- */
function updateClock() {
  const now = new Date();
  document.getElementById("clock").innerText = now.toLocaleTimeString();
}
setInterval(updateClock, 1000);
updateClock();

/* ----------- CHARGEMENT DES TÂCHES ----------- */
async function loadTasks() {
  const res = await fetch(`${API_URL}/tasks?owner=${currentUser}`);
  const tasks = await res.json();

  const list = document.getElementById("taskList");
  list.innerHTML = "";

  tasks.forEach(task => {
    const createdAt = new Date(task.created_at).toLocaleString();

    const li = document.createElement("li");
    li.className = "list-group-item";

    li.innerHTML = `
      <div>
        <strong>${task.title}</strong>
        <small class="text-muted"> (créée le ${createdAt})</small>
        <p>${task.description || ""}</p>
        <div class="d-flex gap-2">
          <button class="btn btn-sm btn-warning" onclick="editTask(${task.id})">
            Modifier
          </button>
          <button class="btn btn-sm btn-danger" onclick="deleteTask(${task.id})">
            Supprimer
          </button>
        </div>
      </div>
    `;
    list.appendChild(li);
  });
}

/* ----------- AJOUT ----------- */
async function addTask() {
  const title = document.getElementById("title").value;
  const description = document.getElementById("description").value;

  if (!title) {
    alert("Le titre est obligatoire !");
    return;
  }

  const res = await fetch(`${API_URL}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: title,
      description: description,
      owner: currentUser
    })
  });

  if (!res.ok) {
    const err = await res.text();
    alert("Erreur backend : " + err);
    return;
  }

  document.getElementById("title").value = "";
  document.getElementById("description").value = "";

  // Rechargement de la liste → c’est la “redirection”
  loadTasks();
}

/* ----------- SUPPRESSION ----------- */
async function deleteTask(id) {
  await fetch(`${API_URL}/tasks/${id}`, { method: "DELETE" });
  loadTasks();
}

/* ----------- MODIFICATION ----------- */
async function editTask(id) {
  const newTitle = prompt("Nouveau titre ?");
  if (newTitle === null) return;

  const newDesc = prompt("Nouvelle description ?");
  if (newDesc === null) return;

  await fetch(`${API_URL}/tasks/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: newTitle,
      description: newDesc
    })
  });

  loadTasks();
}

/* ----------- CHARGEMENT INITIAL ----------- */
loadTasks();
