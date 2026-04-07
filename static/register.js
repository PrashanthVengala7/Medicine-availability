const form = document.getElementById("registerform");
const roleSelect = document.getElementById("role");
const pharmacyField = document.getElementById("pharmacyField");


// ⭐ Show / Hide Pharmacy Field
roleSelect.addEventListener("change", () => {

    if (roleSelect.value === "admin") {
        pharmacyField.style.display = "block";
    } else {
        pharmacyField.style.display = "none";
    }

});


// ⭐ Handle Register Submit
form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const name = document.getElementById("name").value;
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;
    const role = roleSelect.value;

    let pharmacy_name = null;
    let pharmacy_address = null;
    let latitude = null;
    let longitude = null;
    let phone = null;


    if (role === "admin") {
        pharmacy_name = document.getElementById("pharmacy_name").value;
        pharmacy_address = document.getElementById("pharmacy_address").value;
        phone = document.getElementById("pharmacy_phone").value;
        latitude = document.getElementById("latitude").value;
        longitude = document.getElementById("longitude").value;

        if (!pharmacy_name || !pharmacy_address || !latitude || !longitude) {
            alert("Please fill in all pharmacy details.");
            return;
        }

    }

    try {

        const res = await fetch("/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name,
                username,
                password,
                role,
                pharmacy_name,
                phone,
                pharmacy_address,
                latitude,
                longitude
            })
        });

        const data = await res.json();

        if (res.ok) {
            alert("Registration successful!");
            window.location.href = "/dashboard";
        } else {
            alert(data.error || "Registration failed");
        }

    } catch (error) {
        console.error("Registration error:", error);
        alert("Something went wrong: " + error.message);
    }

});

const getLocationBtn = document.getElementById("getLocation");

getLocationBtn.addEventListener("click", () => {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition((position) => {
            document.getElementById("latitude").value = position.coords.latitude;
            document.getElementById("longitude").value = position.coords.longitude;
        });
    } else {
        alert("Geolocation is not supported by this browser.");
    }
});

