const API = "http://127.0.0.1:5000/api/sensor-data";

async function updateDashboard() {
  const connection = document.getElementById("connection");

  try {
    const response = await fetch(API);

    if (!response.ok) {
      throw new Error("Backend response error");
    }

    const data = await response.json();

    document.getElementById("room").textContent = data.room;

    document.getElementById("occupancy").textContent =
      data.occupancy ? "🟢 Occupied" : "⚪ Vacant";

    document.getElementById("temperature").textContent =
      data.temperature;

    document.getElementById("light").textContent =
      data.light;

    document.getElementById("power").textContent =
      data.power;

    document.getElementById("energy").textContent =
      data.energy_today;

    document.getElementById("lights").textContent =
      data.lights ? "ON" : "OFF";

    document.getElementById("fan").textContent =
      data.fan ? "ON" : "OFF";

    document.getElementById("saving").textContent =
      data.estimated_saving;

    document.getElementById("updated").textContent =
      "Last update: " + new Date().toLocaleTimeString();

    connection.textContent = "● Backend Online";

  } catch (error) {
    console.error(error);
    connection.textContent = "● Backend Offline";
  }
}

updateDashboard();

setInterval(updateDashboard, 10000);