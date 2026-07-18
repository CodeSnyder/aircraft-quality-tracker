from datetime import datetime

from database import (
    add_nonconformance,
    count_open_defects_by_type,
    create_tables,
    get_aircraft,
    setup_test_data,
)


VALID_SEVERITIES = {"Low", "Medium", "High", "Critical"}
VALID_STATUSES = {"Open", "In Review", "Closed"}


def select_aircraft():
    aircraft = get_aircraft()

    if not aircraft:
        print("\nNo aircraft are available.")
        print("Run option 1 to create the test data first.")
        return None

    print("\nAvailable Aircraft")

    for aircraft_id, model, line_number in aircraft:
        print(
            f"{aircraft_id} - Model {model}, "
            f"Line Number {line_number}"
        )

    while True:
        user_input = input("Select an aircraft ID: ").strip()

        try:
            aircraft_id = int(user_input)
        except ValueError:
            print("Please enter a numeric aircraft ID.")
            continue

        valid_ids = {
            row[0]
            for row in aircraft
        }

        if aircraft_id in valid_ids:
            return aircraft_id

        print("That aircraft ID does not exist.")


def get_required_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be blank.")


def get_choice(prompt, valid_choices):
    choice_lookup = {
        item.lower(): item
        for item in valid_choices
    }

    while True:
        value = input(prompt).strip().lower()

        if value in choice_lookup:
            return choice_lookup[value]

        choices = ", ".join(sorted(valid_choices))
        print(f"Please enter one of the following: {choices}")


def get_valid_date():
    while True:
        date_found = input(
            "Date found (YYYY-MM-DD): "
        ).strip()

        try:
            datetime.strptime(date_found, "%Y-%m-%d")
            return date_found
        except ValueError:
            print("Enter the date in YYYY-MM-DD format.")


def create_new_defect():
    print("\nAdd New Defect")

    aircraft_id = select_aircraft()

    if aircraft_id is None:
        return

    defect_type = get_required_text("Defect type: ")

    severity = get_choice(
        "Severity (Low, Medium, High, Critical): ",
        VALID_SEVERITIES,
    )

    area = get_required_text("Area or location: ")
    date_found = get_valid_date()

    status = get_choice(
        "Status (Open, In Review, Closed): ",
        VALID_STATUSES,
    )

    nc_id = add_nonconformance(
        aircraft_id=aircraft_id,
        defect_type=defect_type,
        severity=severity,
        area=area,
        date_found=date_found,
        status=status,
    )

    print(f"\nDefect NC-{nc_id} added successfully.")


def main():
    create_tables()

    while True:
        print("\nAircraft Quality Tracker")
        print("1 - Setup Test Data")
        print("2 - View Open Defects By Type")
        print("3 - Add New Defect")
        print("4 - Exit")

        menu_choice = input("Select an option: ").strip()

        if menu_choice == "1":
            setup_test_data()
            print("Test data created successfully.")

        elif menu_choice == "2":
            count_open_defects_by_type()

        elif menu_choice == "3":
            create_new_defect()

        elif menu_choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()