const checkIntercal = 5000

async function HealthCheck(){
    try {
        const response = await fetch("/health");

        if (!response.ok) {
            throw new Error(response.statusText);
        }

        const data = await response.json();
        if (data?.status === "ok") {
            document.getElementById("OverallHealth").innerHTML = "AcCsesGuard   |   healthy"; // TODO: Make a prettier view for health
        } else {
            document.getElementById("OverallHealth").innerHTML = "Not Healthy";
        }
    } catch (error) {
        console.log(error.message);
        return "Error while fetching health data";
    }
}

HealthCheck();
setInterval(() => {HealthCheck();}, checkIntercal);