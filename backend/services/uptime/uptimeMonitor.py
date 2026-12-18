import subprocess

def ping_service(service_id, db):
    if service_id is None or service_id == "":
        return "Service not found"

    service_ip, _ = db.get_service_information(service_id)
    result = subprocess.run(
        ["ping", "-n", "-c", "1", "-W", "2", service_ip],
        capture_output=True,
        text=True,
        timeout=3,
        check=False,
    )
    return result.returncode == 0