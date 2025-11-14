const API_BASE = "http://localhost:8000";

const stations = [
    "Majestic",
    "MG Road",
    "Indiranagar",
    "Krishnarajapuram",
    "Whitefield",
    "Nagasandra",
    "Silk Institute",
    "Yelachenahalli",
    "Jayanagar",
    "Vijayanagar",
    "Mahalakshmi",
    "Kengeri"
];

function loadStationDropdowns() {
    let fromSel = document.getElementById("fromStation");
    let toSel = document.getElementById("toStation");

    stations.forEach(st => {
        let opt1 = document.createElement("option");
        opt1.textContent = st;
        opt1.value = st;

        let opt2 = opt1.cloneNode(true);

        fromSel.appendChild(opt1);
        toSel.appendChild(opt2);
    });
}

loadStationDropdowns();

// ACTION BUTTON
document.getElementById("searchBtn").addEventListener("click", async () => {
    const fromStation = document.getElementById("fromStation").value;
    const toStation = document.getElementById("toStation").value;

    if (fromStation === toStation) {
        alert("Please select two different stations.");
        return;
    }

    document.getElementById("output").classList.remove("hidden");

    const url = `${API_BASE}/ridership?from_station=${fromStation}&to_station=${toStation}`;

    try {
        const res = await fetch(url);
        const data = await res.json();

        // RIDERSHIP
        document.getElementById("ridershipValue").textContent =
            data.ridership.toLocaleString() + " riders/day";

        document.getElementById("timestamp").textContent =
            "Updated: " + data.timestamp;

        // LOCATION
        document.getElementById("fromLoc").innerHTML =
            `Lat: ${data.from_location.lat}<br>Lon: ${data.from_location.lon}`;

        document.getElementById("toLoc").innerHTML =
            `Lat: ${data.to_location.lat}<br>Lon: ${data.to_location.lon}`;

        // GRAPH
        document.getElementById("ridershipGraph").src = data.graph_url;

    } catch (err) {
        console.error(err);
        alert("Error fetching data. Is backend running?");
    }
});
