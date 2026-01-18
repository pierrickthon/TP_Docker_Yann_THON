function loadProfiles() {
  let profiles = JSON.parse(localStorage.getItem("profiles")) || ["Yann", "Renaud"];

  const container = document.getElementById("profiles");
  container.innerHTML = "";

  profiles.forEach(name => {
    const div = document.createElement("div");
    div.className = "profile";
    div.innerText = name;
    div.onclick = () => selectProfile(name);
    container.appendChild(div);
  });
}

function selectProfile(name) {
  localStorage.setItem("currentUser", name);
  window.location.href = "todo.html";
}

function addProfile() {
  const name = prompt("Nom du nouveau profil :");
  if (!name) return;

  let profiles = JSON.parse(localStorage.getItem("profiles")) || [];
  profiles.push(name);
  localStorage.setItem("profiles", JSON.stringify(profiles));
  loadProfiles();
}

loadProfiles();
