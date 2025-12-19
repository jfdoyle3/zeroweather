import subprocess
import re

def scan_wifi():
    # Run the scan command
    # Use sudo if your user doesn't have permission to scan
    cmd = ["sudo", "iwlist", "wlan0", "scan"]
    result = subprocess.check_output(cmd).decode('utf-8')

    cells = result.split('Cell ')
    wifi_list = []

    for cell in cells[1:]:
        # Find MAC Address (BSSID)
        mac = re.search(r'Address: ([\dA-F:]{17})', cell, re.I)
        # Find Signal Level (dBm)
        signal = re.search(r'Signal level=(-?\d+) dBm', cell)
        
        if mac and signal:
            wifi_list.append({
                "macAddress": mac.group(1),
                "signalStrength": int(signal.group(1))
            })
    
    return wifi_list

# Test the scan
networks = scan_wifi()
for n in networks:
    print(f"Found: {n['macAddress']} | Signal: {n['signalStrength']} dBm")
