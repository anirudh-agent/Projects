const API_BASE_URL = "http://127.0.0.1:5000";

// Load locations on window start
window.onload = async function() {
    try {
        const response = await fetch(`${API_BASE_URL}/get_location_names`);
        if (!response.ok) throw new Error("Network response was not ok");
        
        const data = await response.json();
        const locations = data.locations;
        const dropdown = document.getElementById("uiLocations");
        
        dropdown.innerHTML = '<option value="" disabled selected>Select a location</option>';
        
        locations.forEach(loc => {
            const opt = document.createElement("option");
            opt.value = loc;
            opt.innerHTML = loc;
            dropdown.appendChild(opt);
        });
    } catch (error) {
        console.error("Error fetching locations:", error);
        document.getElementById("uiLocations").innerHTML = '<option value="" disabled>Error loading locations</option>';
    }
};

async function predictPrice() {
    const sqft = document.getElementById("uiSqft").value;
    const bhk = document.querySelector('input[name="bhk"]:checked').value;
    const bath = document.querySelector('input[name="bath"]:checked').value;
    const location = document.getElementById("uiLocations").value;
    
    const resultContainer = document.getElementById("resultContainer");
    const resultValue = document.getElementById("resultValue");
    const errorValue = document.getElementById("errorValue");
    const btn = document.getElementById("predictBtn");

    // Reset UI
    resultContainer.style.display = "block";
    resultValue.innerText = "Calculating...";
    errorValue.innerText = "";
    btn.disabled = true;

    try {
        const response = await fetch(`${API_BASE_URL}/predict_home_price`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                total_sqft: sqft,
                bhk: bhk,
                bath: bath,
                location: location
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong!");
        }

        resultValue.style.color = "#10b981"; // Success green
        resultValue.innerText = `₹ ${data.estimated_price} Lakhs`;

    } catch (error) {
        resultValue.innerText = "";
        errorValue.innerText = error.message;
    } finally {
        btn.disabled = false;
    }
}