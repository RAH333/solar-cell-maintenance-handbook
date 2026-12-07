"""
Reliability & Maintenance Metrics Calculator (MTTR, MTBF, Availability, OEE)
Useful for tracking equipment performance in solar cell manufacturing lines.
"""


def calculate_metrics():
    print("=== Solar Cell Maintenance Reliability Calculator ===\n")

    try:
        planned_production_time = float(
            input("Enter Planned Production Time (hours): ")
        )
        downtime_hours = float(input("Enter Total Breakdown Downtime (hours): "))
        breakdown_count = int(input("Enter Total Number of Breakdowns: "))

        if planned_production_time <= 0 or downtime_hours < 0 or breakdown_count < 0:
            print("\nError: Please enter positive numbers.")
            return

        operating_time = planned_production_time - downtime_hours
        if operating_time < 0:
            print("\nError: Downtime cannot exceed planned production time.")
            return

        availability = (operating_time / planned_production_time) * 100

        if breakdown_count > 0:
            mttr = downtime_hours / breakdown_count
            mtbf = operating_time / breakdown_count
        else:
            mttr = 0.0
            mtbf = operating_time

        print("\n--- Maintenance Results ---")
        print(f"Operating Time : {operating_time:.2f} hrs")
        print(f"Availability   : {availability:.2f}%")
        print(f"MTTR           : {mttr:.2f} hrs/breakdown (Target: Low)")
        print(f"MTBF           : {mtbf:.2f} hrs/breakdown (Target: High)")

        calc_oee = input("\nCalculate full OEE? (y/n): ").strip().lower()
        if calc_oee == "y":
            performance = float(input("Enter Performance Rate (%): "))
            quality = float(input("Enter Quality Yield Rate (%): "))
            oee = (
                (availability / 100) * (performance / 100) * (quality / 100) * 100
            )
            print(f"Overall OEE    : {oee:.2f}% (World-Class Benchmark: 85.00%)")

    except ValueError:
        print("\nInvalid input. Please enter numeric values only.")


if __name__ == "__main__":
    calculate_metrics()
  
