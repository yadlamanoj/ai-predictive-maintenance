
import urllib.request
import csv
import io

url = "http://sensor-server:8000/sensors.csv"

response = urllib.request.urlopen(url)
data = response.read().decode()

reader = csv.DictReader(io.StringIO(data))
machines = list(reader)

temperatures = [
    float(machine["temperature"])
    for machine in machines
]

average_temperature = sum(temperatures) / len(temperatures)

print("AI Predictive Maintenance")
print("-------------------------")
print("Total Machines:", len(machines))
print("Average Temperature:", round(average_temperature, 2), "C")

print("\nMachines with Warnings:")

for machine in machines:
    if machine["status"] == "WARNING":
        print(machine["machine_id"], "-", machine["temperature"], "C")

