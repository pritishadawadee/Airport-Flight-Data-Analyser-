"""
****************************************************************************
Additional info
 1. I declare that my work contains no examples of misconduct, such as
 plagiarism, or collusion.
 2. Any code taken from other sources is referenced within my code solution.
 3. Student ID: w2148849
 4. Date: November 2025
****************************************************************************
"""
from graphics import *
import csv
import math
import re # Used for regex to check temperature in weather conditions

# --- Global Data Structures (From Coursework Spec) ---
# Table 2- All airport codes used in the survey [cite: 64]
AIRPORTS = {
    "LHR": "London Heathrow",
    "MAD": "Madrid Adolfo Suárez-Barajas",
    "CDG": "Charles De Gaulle International",
    "IST": "Istanbul Airport International",
    "AMS": "Amsterdam Schiphol",
    "LIS": "Lisbon Portela",
    "FRA": "Frankfurt Main",
    "FCO": "Rome Fiumicino",
    "MUC": "Munich International",
    "BCN": "Barcelona International"
}

# Table 3 all airline IATA codes used in the survey [cite: 66]
AIRLINES = {
    "BA": "British Airways",
    "AF": "Air France",
    "AY": "Finnair",
    "KL": "KLM",
    "SK": "Scandinavian Airlines",
    "TP": "TAP Air Portugal",
    "TK": "Turkish Airlines",
    "W6": "Wizz Air",
    "U2": "easyJet",
    "FR": "Ryanair",
    "A3": "Aegean Airlines",
    "SN": "Brussels Airlines",
    "EK": "Emirates",
    "QR": "Qatar Airways",
    "IB": "Iberia",
    "LH": "Lufthansa"
}

data_list = []   # An empty list to load and hold data from csv file [cite: 51]
SELECTED_AIRPORT_CODE = ""
SELECTED_YEAR = ""
SELECTED_FULL_NAME = ""
SELECTED_FILE_NAME = ""

# --- CSV Loading Function (Provided in template) ---
def load_csv(CSV_chosen):
    """
    Loads any csv file by name into the global list 'data_list' with error handling.
    Returns True on success, False on failure.
    """
    global data_list
    data_list = [] # Clear data from previous run
    try:
        with open(CSV_chosen, 'r') as file:
            csvreader = csv.reader(file)
            header = next(csvreader)
            for row in csvreader:
                data_list.append(row)
        print(f"File '{CSV_chosen}' loaded successfully.")
        return True # File loaded
    except FileNotFoundError:
        print(f"Error: The data file '{CSV_chosen}' was not found in the directory.")
        return False # File not found

# --- Task A: Input Validation (15 marks) ---
def get_valid_city_code():
    """
    Prompts the user for a 3-letter city code and validates:
    1. Length is 3 characters[cite: 75].
    2. Code is one of the valid codes in AIRPORTS (Table 2)[cite: 79].
    Allows for and converts lowercase input[cite: 83, 84].
    """
    while True:
        # Prompt for city code
        city_code_input = input("Please enter a three-letter city code: ").upper() # Convert to upper case [cite: 84]

        # Validation A1: Check length [cite: 75, 217]
        if len(city_code_input) != 3:
            print("Wrong code length - please enter a three-letter city code:")
            continue

        # Validation A1: Check if valid code (Table 2) [cite: 79, 217]
        if city_code_input not in AIRPORTS:
            print("Unavailable city code - please enter a valid city code:")
            continue

        return city_code_input

def get_valid_year():
    """
    Prompts the user for a 4-digit year and validates:
    1. Input is an integer (Wrong data type)[cite: 80].
    2. Year is in the range 2000 to 2025 (Out of range)[cite: 81].
    """
    while True:
        # Prompt for year
        year_input = input("Please enter the year required in the format YYYY: ")

        # Validation A2: Check data type (must be convertible to int) [cite: 80, 217]
        try:
            year_int = int(year_input)
        except ValueError:
            print("Wrong data type - please enter a four-digit year value:")
            continue

        # Validation A2: Check length (4 digits) and range [cite: 80, 81, 217]
        if len(year_input) != 4 or not (2000 <= year_int <= 2025):
            print("Out of range - please enter a value from 2000 to 2025:")
            continue

        return str(year_int)

def get_valid_airline_code():
    """
    Prompts the user for a 2-character airline code for the histogram (Task D)
    and validates it against AIRLINES (Table 3)[cite: 82, 141].
    """
    while True:
        airline_code_input = input("Enter a two-character Airline code to plot a histogram: ").upper() # Convert to upper case

        # Validation A4: Check if valid airline code (Table 3) [cite: 82, 141, 217]
        if airline_code_input not in AIRLINES:
            print("Unavailable Airline code please try again.") # [cite: 143]
            continue
        
        return airline_code_input

def task_a_input_validation():
    """
    Manages input, validation, file construction, and loads the CSV.
    Loops until a valid, existing CSV file is loaded.
    """
    global SELECTED_AIRPORT_CODE, SELECTED_YEAR, SELECTED_FULL_NAME, SELECTED_FILE_NAME
    
    file_loaded = False
    while not file_loaded:
        # Get valid airport code and year
        SELECTED_AIRPORT_CODE = get_valid_city_code()
        SELECTED_YEAR = get_valid_year()
        
        # Construct the file name
        SELECTED_FILE_NAME = f"{SELECTED_AIRPORT_CODE}{SELECTED_YEAR}.csv"
        SELECTED_FULL_NAME = AIRPORTS[SELECTED_AIRPORT_CODE]
        
        # Attempt to load the file
        file_loaded = load_csv(SELECTED_FILE_NAME)
        
        if file_loaded:
            # Only print success message if the file was actually loaded
            print("\n******************************************************************")
            print(f"Planes departing {SELECTED_FULL_NAME} {SELECTED_YEAR}")
            print(f"{SELECTED_FILE_NAME} selected")
            print("******************************************************************\n")
        else:
            # If load_csv returns False, the loop continues to ask for new input
            print("Please try again with a different City Code/Year combination.")
            
# --- Helper Functions for Task B Calculations ---

def parse_distance(distance_str):
    """Converts distance string (miles) to float, handling potential errors."""
    try:
        return float(distance_str)
    except ValueError:
        return 0.0

def parse_temp(weather_str):
    """
    Extracts the temperature (integer) from the weather string (e.g., '18°C clear').
    Returns None if temperature cannot be found.
    """
    # Regex to find an integer followed by '°C'
    match = re.search(r'(\d+)\s*°C', weather_str)
    if match:
        try:
            return int(match.group(1))
        except ValueError:
            return None
    return None

def is_delayed(scheduled_time, actual_time):
    """
    Checks if a flight is delayed by comparing scheduled and actual departure times.
    The times are strings in HH:MM format (GMT)[cite: 35, 36].
    A delay occurs if ActualDeparture != ScheduledDeparture.
    """
    return actual_time != scheduled_time

# --- Task B: Outcomes (24 marks) ---
def task_b_outcomes():
    """
    Calculates the 10 specific outcomes required by the brief [cite: 93-102] 
    and prints them to the shell window[cite: 91].
    """
    if not data_list:
        print("Error: No data loaded for Task B.")
        return []

    # 1. Total number of departure flights [cite: 93]
    total_flights = len(data_list)
    
    # Initialise counters/accumulators
    terminal_two_count = 0 
    under_600_miles_count = 0
    air_france_count = 0
    temp_below_15_count = 0
    ba_count = 0
    af_delayed_count = 0
    
    # Set to track hours with rain for item 9
    rain_hours = set()
    
    # Dictionary to count destinations for item 10
    destination_counts = {}

    for row in data_list:
        # Data indexes (based on Table 1)[cite: 31]:
        # 1: FlightNum (e.g., 'BA880')
        # 2: Scheduled Depature (e.g., '00:01')
        # 3: Actual Departure (e.g., '00:01')
        # 4: Destination (e.g., 'FRA')
        # 5: Distance miles (e.g., '407')
        # 8: Departure Terminal (e.g., '2')
        # 10: Weather Conditions (e.g., '18°C clear')

        flight_num = row[1]
        destination_code = row[4]
        distance_miles = parse_distance(row[5])
        departure_terminal = row[8]
        weather = row[10]
        scheduled_dep = row[2]
        actual_dep = row[3]

        # 2. Total number of flights departing from Terminal 2 [cite: 94]
        if departure_terminal == '2':
            terminal_two_count += 1

        # 3. Total number of departures on flights that are under 600 miles [cite: 95]
        if distance_miles < 600:
            under_600_miles_count += 1
        
        # Check Airline Code (first two characters of FlightNum) [cite: 34]
        airline_code = flight_num[:2].upper()
        
        # 4. Total number of departure flights by Air France aircraft (AF) [cite: 96]
        if airline_code == 'AF':
            air_france_count += 1
            # 8. Percentage of Air France flights with a delayed departure [cite: 100]
            if is_delayed(scheduled_dep, actual_dep):
                af_delayed_count += 1
        
        # 6 & 7. British Airways (BA) count [cite: 98, 99]
        if airline_code == 'BA':
            ba_count += 1

        # 5. Total number of flights departing in temperatures below 15°C [cite: 97]
        temperature = parse_temp(weather)
        if temperature is not None and temperature < 15:
            temp_below_15_count += 1

        # 9. Total number of hours of rain (WeatherConditions) [cite: 101]
        if 'rain' in weather.lower():
            # Get the hour from the Scheduled Departure time (HH) [cite: 35]
            hour = scheduled_dep[:2]
            # Since data is recorded once every hour[cite: 101], we only need the hour.
            rain_hours.add(hour)
            
        # 10. Least common destination count [cite: 102]
        destination_counts[destination_code] = destination_counts.get(destination_code, 0) + 1

    # --- Calculations for derived metrics ---
    
    # 6. The average number of British Airways departures per hour (12-hour period) [cite: 98]
    ba_avg_per_hour = round(ba_count / 12, 2)
    
    # 7. The percentage of total departures that are British Airways aircraft [cite: 99]
    ba_percentage = round((ba_count / total_flights) * 100, 2) if total_flights > 0 else 0.0
    
    # 8. The percentage of Air France flights with a delayed departure [cite: 100]
    af_delayed_percentage = round((af_delayed_count / air_france_count) * 100, 2) if air_france_count > 0 else 0.0
    
    # 9. The total number of hours of rain [cite: 101]
    total_rain_hours = len(rain_hours)
    
    # 10. The full name of the least common destination [cite: 102]
    least_common_destinations_names = []
    if destination_counts:
        min_count = min(destination_counts.values())
        
        # Get all destination codes that match the minimum count
        least_common_codes = [code for code, count in destination_counts.items() if count == min_count]
        
        # Convert codes to full names (using the AIRPORTS dict for destinations)
        for code in least_common_codes:
            # Check if the destination code is a known airport from Table 2
            if code in AIRPORTS:
                least_common_destinations_names.append(AIRPORTS[code])
            else:
                # Fallback for destinations not in Table 2 (though not specified in brief)
                least_common_destinations_names.append(code)
    
    # Final list of outcomes for printing/saving
    outcomes_list = [
        f"The total number of flights from this airport was {total_flights}",                                         # 1
        f"The total number of flights departing Terminal Two was {terminal_two_count}",                              # 2
        f"The total number of departures on flights under 600 miles was {under_600_miles_count}",                    # 3
        f"There were {air_france_count} Air France flights from this airport",                                       # 4
        f"There were {temp_below_15_count} flights departing in temperatures below 15 degrees",                       # 5
        f"There was an average of {ba_avg_per_hour} British Airways flights per hour from this airport",             # 6
        f"British Airways planes made up {ba_percentage}% of all departures",                                        # 7
        f"{af_delayed_percentage}% of Air France departures were delayed",                                           # 8
        f"There were {total_rain_hours} hours in which rain fell",                                                   # 9
        f"The least common destinations are {least_common_destinations_names}"                                       # 10
    ]
    
    # --- Output B2: Format results to shell [cite: 104] ---
    print("******************************************************************")
    print(f"File {SELECTED_FILE_NAME} selected Planes departing {SELECTED_FULL_NAME} {SELECTED_YEAR}")
    print("******************************************************************")
    
    # Print the calculated outcomes [cite: 217]
    for outcome in outcomes_list:
        print(outcome)

    print("******************************************************************")
    
    return outcomes_list

# --- Task C: Save Results as a Text File (5 Marks) ---
def task_c_save_results(outcomes):
    """
    Saves the selected airport name, year, and all Task B outcomes to 'results.txt'.
    Appends new results without overwriting previous runs (Task C2)[cite: 121, 122, 217].
    """
    header_line = f"File {SELECTED_FILE_NAME} selected Planes departing {SELECTED_FULL_NAME} {SELECTED_YEAR}\n"
    separator = "************************************************************************************\n"
    
    # Open file in append mode ('a') to prevent overwriting (Task C2) [cite: 122, 217]
    with open("results.txt", "a") as f:
        f.write(header_line)
        f.write(separator)
        for outcome in outcomes:
            f.write(outcome + "\n")
        f.write("\n") # Add a newline for separation between runs

# --- Task D: Histogram (24 marks) ---
def calculate_hourly_departures(airline_code):
    """
    Calculates the total number of departing flights for the selected airline 
    for each hour of the twelve-hour survey (00:00 to 11:00).
    Returns a dictionary: {hour_string: count}.
    """
    hourly_counts = {f"{h:02d}": 0 for h in range(12)} # Initialize 00 to 11
    
    target_airline_code = airline_code.upper()
    
    for row in data_list:
        # Check Airline Code (first two characters of FlightNum) [cite: 34]
        flight_num = row[1]
        airline_code_in_data = flight_num[:2].upper()
        
        if airline_code_in_data == target_airline_code:
            # Get the hour from the Scheduled Departure time (HH:MM) [cite: 35]
            scheduled_dep = row[2]
            hour = scheduled_dep[:2]
            
            if hour in hourly_counts:
                hourly_counts[hour] += 1
                
    return hourly_counts

def task_d_histogram():
    """
    Prompts for an airline code, calculates hourly departures, and displays a
    horizontal histogram using the graphics.py module[cite: 138, 145].
    """
    # D1. Program requests a two-character airline code and validates it [cite: 140, 217]
    airline_code = get_valid_airline_code() 
    airline_full_name = AIRLINES[airline_code]
    
    # Calculate data for histogram
    hourly_data = calculate_hourly_departures(airline_code)
    
    # Calculate max value for scaling (D5) [cite: 148, 217]
    max_flights = max(hourly_data.values()) if hourly_data else 1
    
    # --- Histogram Rendering ---
    
    # D2. Create window with title [cite: 147, 217]
    win_width = 800
    win_height = 500
    win = GraphWin("Histogram", win_width, win_height)
    win.setBackground("lavender") # Background color (D6 - good design) [cite: 149]
    
    # Title (D2)
    title_text = f"Departures by hour for {airline_full_name} from {SELECTED_FULL_NAME} {SELECTED_YEAR}"
    title = Text(Point(win_width / 2, 30), title_text)
    title.setSize(16)
    title.setStyle("bold")
    title.draw(win)

    # Margins and dimensions
    margin_x = 100
    margin_y = 70
    bar_height = 30
    gap = 0 # No gap between bars
    total_bar_space = bar_height + gap
    
    # Max bar length calculation for scaling (D5) [cite: 148, 217]
    max_bar_length = win_width - 2 * margin_x - 100 # Leave space for the number
    
    # Y-axis Label (D3) [cite: 151, 217]
    y_label_text = Text(Point(margin_x / 2, 250), "Hours\n00:00\nto\n12:00")
    y_label_text.setSize(10)
    y_label_text.draw(win)

    # Draw bars (D4) [cite: 146, 217]
    for i, (hour, count) in enumerate(sorted(hourly_data.items())):
        y_center = margin_y + (i * total_bar_space) + (bar_height / 2)
        
        # Y-axis Hour Label (D3)
        hour_label = Text(Point(margin_x - 20, y_center), hour)
        hour_label.setSize(10)
        hour_label.draw(win)
        
        # Bar length scaled by max_flights (D5)
        bar_length = (count / max_flights) * max_bar_length if max_flights > 0 else 0
        
        # Draw the rectangle (Horizontal bar - D4)
        bar = Rectangle(Point(margin_x, y_center - bar_height / 2),
                        Point(margin_x + bar_length, y_center + bar_height / 2))
        bar.setFill("light pink") # Color scheme (D6)
        bar.setOutline("pink")
        bar.draw(win)
        
        # Numerical Value at the end of the bar (D4) [cite: 146]
        number_text = Text(Point(margin_x + bar_length + 20, y_center), str(count))
        number_text.setSize(10)
        number_text.draw(win)
        
    # Wait for a mouse click to close the window
    print("A histogram window has popped up. Click on the window to close it.")
    win.getMouse()
    win.close()
    
# --- Task E: Program Loops (8 Marks) ---
def main_program_loop():
    """
    Controls the main program flow, allowing the user to process multiple CSV files.
    """
    
    run_again = 'Y'
    while run_again == 'Y':
        # E1. Program starts by getting input
        task_a_input_validation()
        
        # E2. Program reruns clearing all variables/data list implicitly [cite: 161, 217]
        # (data_list is cleared in load_csv, and global vars are overwritten in task_a_input_validation)
        
        # Run Task B
        outcomes = task_b_outcomes()
        
        # Run Task C
        task_c_save_results(outcomes)
        
        # Run Task D
        task_d_histogram()
        
        # E1. Ask user to select a new data file [cite: 159, 160]
        while True:
            # Include code to catch lower case letter input (Task E1) [cite: 163, 217]
            user_input = input("Do you want to select a new data file? Y/N: ").upper()
            if user_input in ['Y', 'N']:
                run_again = user_input
                break
            else:
                print("Invalid input. Please enter Y or N.")

    # E1. Program ends when user inputs 'N' [cite: 163, 217]
    print("Thank you. End of run")

# --- Main Execution ---
if __name__ == "__main__":
    main_program_loop()