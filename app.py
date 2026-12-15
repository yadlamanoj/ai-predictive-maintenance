
def classify_temperature(temperature):
    if temperature >= 80:
        return "WARNING"
    else:
        return "NORMAL"


def main():
    print("Welcome to AI Predictive Maintenance")
    print("System Status: Running")

    machine_id = "M001"
    temperature = 85

    print("Machine ID:", machine_id)
    print("Temperature:", temperature, "C")

    status = classify_temperature(temperature)

    if status == "WARNING":
        print("WARNING: High temperature detected")
    else:
        print("Machine Status: Normal")


if __name__ == "__main__":
    main()
