from database import create_tables
from database import setup_test_data
from database import count_open_defects_by_type


def main():
    create_tables()

    print("\nAircraft Quality Tracker")
    print("1 - Setup Test Data")
    print("2 - View Open Defects By Type")

    choice = input("Select an option: ")

    if choice == "1":
        setup_test_data()

    elif choice == "2":
        count_open_defects_by_type()

    else:
        print("Invalid option")


if __name__ == "__main__":
    main()