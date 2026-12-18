import subprocess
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
# TODO: Add setting to set max worker
def register_service_monitoring(db, max_workers=10 ):
    """
    Register a service monitoring for all services in the database
    :param db:
    :return:
    """
    all_services = db.get_all_services()
    targets = [sid for sid in all_services]

    results = {}
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(ping_service, sid, db): sid
            for sid in targets
        }
        for future in as_completed(futures):
            sid = futures[future]
            try:
                dprint(f"Registering service {sid}")
                results[sid] = future.result()
            except Exception:
                results[sid] = False

    return results