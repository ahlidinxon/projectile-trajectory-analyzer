import math
import csv
import matplotlib.pyplot as plt


def analyze_flight(velocity, angle_deg):
    g = 9.81
    rad = math.radians(angle_deg)
    vx = velocity * math.cos(rad)
    vy = velocity * math.sin(rad)

    flight_time = (2 * vy) / g
    max_height = (vy ** 2) / (2 * g)
    horizontal_range = vx * flight_time
    return flight_time, max_height, horizontal_range


def get_trajectory(velocity, angle_deg, dt=0.05):
    g = 9.81
    rad = math.radians(angle_deg)
    vx = velocity * math.cos(rad)
    vy = velocity * math.sin(rad)

    x_points = []
    y_points = []
    t = 0.0

    while True:
        x = vx * t
        y = (vy * t) - (0.5 * g * (t ** 2))
        if y < 0 and t > 0:
            break
        x_points.append(x)
        y_points.append(y)
        t += dt

    return x_points, y_points


def export_to_csv(data, filename="projectile_report.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Velocity (m/s)", "Angle (degrees)",
            "Flight Time (s)", "Max Height (m)", "Horizontal Range (m)"
        ])
        for row in data:
            writer.writerow([round(val, 2) for val in row])


projectile_report = []

while True:
    try:
        velocity = input(
            "Enter the velocity in m/s or type 'Quit' to exit the program: "
        ).strip()

        if velocity.lower() == "quit":
            if projectile_report:
                export_to_csv(projectile_report)
                print("All data has been saved to 'projectile_report.csv'.")

                for row in projectile_report:
                    v, ang = row[0], row[1]
                    x, y = get_trajectory(v, ang)
                    plt.plot(x, y, label=f"v={v} m/s, {ang}°")

                plt.title("Projectile Trajectory Analysis")
                plt.xlabel("Horizontal Distance (m)")
                plt.ylabel("Height (m)")
                plt.grid(True)
                plt.legend()
                plt.show()

            print("Exiting the program.")
            break

        velocity = float(velocity)
        angle = float(input("Enter the launch angle in degrees: ").strip())

        if velocity <= 0 or angle < 0 or angle > 90:
            print(
                "Velocity must be greater than 0 and angle must be between 0 and 90 degrees.")
            continue

        flight_time, max_height, horizontal_range = analyze_flight(
            velocity, angle)
        print(
            f"Flight Time: {flight_time:.2f} s | "
            f"Max Height: {max_height:.2f} m | "
            f"Range: {horizontal_range:.2f} m"
        )
        projectile_report.append([
            velocity, angle, flight_time, max_height, horizontal_range
        ])

    except ValueError:
        print("Invalid input. Please enter numeric values for velocity and angle.")
        continue
