
async function calculate(operation) {

    var num1 = document.getElementById("num1").value;
    var num2 = document.getElementById("num2").value;

    if (num1 === "" || num2 === "") {
        document.getElementById("result").innerText =
            "Please enter both numbers";
        return;
    }

    try {
        const url = `http://127.0.0.1:8001/${operation}?num1=${encodeURIComponent(num1)}&num2=${encodeURIComponent(num2)}`;

        const response = await fetch(url, {
            method: "POST"
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

        document.getElementById("result").innerText =
            data.result !== undefined ? data.result : data.error;

    } catch (error) {
        document.getElementById("result").innerText =
            "Error: " + error.message;
    }
}
