
def manage_parking(capacity, vehicles):
    if capacity <= 0:
        raise ValueError("Capacity must be positive.")

    parked = []

    for vehicle in vehicles:
        if vehicle in parked:
            print(f"{vehicle}: Duplicate vehicle.")

        elif len(parked) >= capacity:
            print(f"{vehicle}: Parking full.")

        else:
            parked.append(vehicle)
            print(f"{vehicle}: Entry accepted.")

    available = capacity - len(parked)

    print(f"\nTotal capacity: {capacity}")
    print(f"Occupied spaces: {len(parked)}")
    print(f"Available spaces: {available}")

    return available


if __name__ == "__main__":
    vehicles = ["CAR001", "CAR002", "CAR001", "CAR003", "CAR004"]

    manage_parking(3, vehicles)
