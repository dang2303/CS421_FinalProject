from mystatistics import MyStatistics
import os
import sys
import configparser

def get_resource_path(relative_path):
    # For external files (like config), always look next to the executable/script
    if getattr(sys, 'frozen', False):
        # Running as compiled executable - look next to the .exe
        base_path = os.path.dirname(sys.executable)
    else:
        # Running as Python script - look next to the .py file
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)

def load_numbers_from_config():
    config = configparser.ConfigParser()
    config_path = get_resource_path('configuration/data.ini')

    try:
        config.read(config_path)
        numbers_string = config.get('Numbers', 'values')

        if not numbers_string:
            raise Exception

        # Split by comma and strip whitespace
        raw_list = [item.strip() for item in numbers_string.split(',')]
        numbers = []
        if len(raw_list) > 1:
            for item in raw_list:
                try:
                    numbers.append(float(item))
                except ValueError:
                    raise Exception
        else:
            raise Exception
        return numbers
    except Exception as e:
        print(f"Error loading configuration: {e}")
        print(f"Looking for config at: {config_path}")
        input("Press enter to stop processing...")
        return []

def display_menu():
    print("\n" + "=" * 50)
    print("Select calculations to display:")
    print("1. Mean")
    print("2. Median")
    print("3. Mode")
    print("4. Standard Deviation")
    print("5. Variance")
    print("6. All")
    print("7. Quit")
    print("=" * 50)

def display_statistics(stats_obj, choices):
    print("\n" + "-" * 50)
    print("RESULTS:")

    if '6' in choices or 'all' in [c.lower() for c in choices]:
        choices = ['1', '2', '3', '4', '5']
    if '1' in choices:
        print(f"Mean: {stats_obj.get_mean():.2f}")
    if '2' in choices:
        print(f"Median: {stats_obj.get_median():.2f}")
    if '3' in choices:
        print(f"Mode: {stats_obj.get_mode()}")
    if '4' in choices:
        print(f"Standard Deviation: {stats_obj.get_standard_deviation():.2f}")
    if '5' in choices:
        print(f"Variance: {stats_obj.get_variance():.2f}")

    print("-" * 50)

def main():
    print("Statistical Analysis Program")
    print("=" * 50)
    numbers = load_numbers_from_config()

    print(", ".join(str(n) for n in numbers))

    stats_obj = MyStatistics(numbers)
    while True:
        display_menu()
        choice = input("Enter your choices (comma-separated): ")

        if '7' in choice:
            print('Thank you for using Statistical Analysis Program!')
            input()
            break

        choices = [c.strip() for c in choice.split(',')]
        display_statistics(stats_obj, choices)


if __name__ == "__main__":
    main()
