import subprocess
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from others import dprint

def ping_service(service_id, db):
    if service_id is None or service_id == "":
        return "Service not found"

    service_ip, service_name = db.get_service_information(service_id)
    try:
        result = subprocess.run(
            ["ping", "-n", "-c", "1", "-W", "2", service_ip],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        return False
    except subprocess.CalledProcessError:
        return False
    except Exception as e:
        print(f"Unexpected error while pinging service {service_name}: {e}")
        return False

# TODO: Add a way to exclude services from monitoring
# TODO: Add setting to set max worker and interval seconds
# TODO: Add latency
def register_service_monitoring(db, max_workers=10, interval_seconds=30) -> None:
    """
    Register a service monitoring for all services in the database
    """
    if interval_seconds <= 0:
        raise ValueError("interval_seconds must be greater than zero")

    while True:
        all_services = db.get_all_services()
        targets = [
            service["ServiceID"]
            for service in all_services
            if "ServiceID" in service
        ]

        results = {}
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(ping_service, sid, db): sid
                for sid in targets
            }
            for future in as_completed(futures):
                sid = futures[future]
                try:
                    dprint(f"Checking service {sid}")
                    results[sid] = future.result()
                except Exception as e:
                    dprint(f"Error checking service {sid}: {e}")
                    results[sid] = False

        db.insert_ping_results(results)
        time.sleep(interval_seconds)