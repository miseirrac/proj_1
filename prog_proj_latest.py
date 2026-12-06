import pandas as pd

#Display menu for 8 options
def display_menu():
    print("")
    print('==============================================')
    print('      SMART EV ADOPTION ANALYTICS SYSTEM   ')
    print('==============================================')
    print('1. Load EV Dataset')
    print('2. Display EV Records')
    print('3. Display Highest EV Population')
    print('4. Display Lowest EV Population')
    print('5. Search EV Records')
    print('6. Update EV Population')
    print('7. Save Updated Dataset')
    print('8. Exit')
    print("")


def main():
    # The choice variable controls the loop and holds the user's menu choice.
    choice = 0
    df = None
    filename = None

    while choice != 8:
        # display the menu.
        display_menu()

        # Get the user's choice.
        choice = int(input('Select an option: '))

        # Perform the selected action.
        if choice == 1:
            #prompt to enter file name. If no .csv, the program will auto add .csv
            new_filename = str(input("Enter CSV file name: "))
            if not new_filename.endswith(".csv"):
                new_filename += ".csv"
            #Will keep prompting until the file can be found. Once loaded successfully, will prompt as well
            try:
                new_df = pd.read_csv(new_filename)
                df = new_df
                filename = new_filename
                print("\nDataset loaded successfully")
                print(f"Total records: {len(df)}")

            except FileNotFoundError:
                print("Dataset not found")


        # If option other than 1 is selected will file being loaded in, will prompt that there is no file loaded.
        elif choice in [2, 3, 4, 5, 6, 7]:

            if df is None:
                print("Please load the dataset first.")
            # If there is a file, the program will notify which file is used.
            else:
                print(f"Using current dataset: {filename}")
                #Display all electric car from the records
                if choice == 2:
                    ev_records = df[df["fuel_type"] == "Electric"]
                    # Display filtered EV records without row index number
                    print(ev_records.to_string(index=False))
                # Display highest EV population
                elif choice == 3:  
                    # Find the EV with the highest number
                    electric_cars = df[df['fuel_type'] == 'Electric']
                    highest_ev = electric_cars.loc[electric_cars['number'].idxmax()]

                    # Display the result of highest electric population
                    print("\n===== HIGHEST ELECTRIC VEHICLE POPULATION =====")
                    print("Year:", highest_ev['year'])

                    print("Fuel Type:", highest_ev['fuel_type'])
                    print("Number:", highest_ev['number'])

                # Display Lowest EV population
                elif choice == 4:  
                    # Find the EV with the lowest number
                    electric_cars = df[df['fuel_type'] == 'Electric']
                    lowest_ev = electric_cars.loc[electric_cars['number'].idxmin()]
                    
                    # Display the result of lowest electric population
                    print("\n===== LOWEST ELECTRIC VEHICLE POPULATION =====")
                    print("Year:", lowest_ev['year'])

                    print("Fuel Type:", lowest_ev['fuel_type'])
                    print("Number:", lowest_ev['number'])

                # Search ev records by make or year
                elif choice == 5:
                    print("1. Search by Year")
                    print("2. Search by Vehicle Make")
                    search_choice = int(input("Select search option: "))
                    # Option 1: Search by year
                    if search_choice == 1:
                        search_year = int(input("Enter year: "))
                        # Find records by year
                        ev_records = df[df["fuel_type"] == "Electric"]
                        search_result = ev_records[ev_records["year"] == search_year]
                        # Display search results
                        if search_result.empty:
                            print("No records found")
                        else:
                            print(search_result.to_string(index=False))

                    # Option 2: Search by car make
                    elif search_choice == 2:
                        search_make = str(input("Enter the vehicle make: "))
                        # Find records by make
                        ev_records = df[df["fuel_type"] == "Electric"]
                        search_result = ev_records[ev_records["make"].astype(str).str.strip().str.lower() == search_make.lower()]
                        #Search result makes sure that lower or uppercase does not affect result
                        if search_result.empty:
                            print("No records found")
                        else:
                            print(search_result.to_string(index=False))
                    # CORRECTED: This else belongs to search_choice
                    else:
                        print("Invalid search option.")

                # Update the population of existing record
                elif choice == 6:  
                    print("\n===== UPDATE EV POPULATION =====")

                    #prompt user for year and vehicle make
                    new_year = int(input('Enter the year: '))
                    new_make = input('Enter the vehicle make: ').strip()

                    # Finding the matching EV record
                    matching_record = df[
                        (df["year"] == new_year) &
                        (df["make"].astype(str).str.strip().str.lower() == new_make.lower()) &
                        (df["fuel_type"].str.strip().str.lower() == "electric")]

                    #Check if the record exists
                    if matching_record.empty:
                        print("Record not found.")

                    else:
                        #Display the current EV population
                        current_population = matching_record["number"].values[0]

                        print("Current Population:", current_population)
                        #prompt to update the new population value
                        new_number = int(input('Enter the new population: '))

                        #ensure population is not negative
                        if new_number < 0:
                            print("Population cannot be negative.")

                        else:
                            #Display records of confirmed information
                            print(f"\nConfirm new record: {new_year}, {new_make}, Electric, {new_number}")

                            confirm = input("Update this record? (y/n): ")
                            #update if confirmed by the user
                            if confirm.lower() == "y":
                                #update the matching record
                                df.loc[(df["year"] == new_year) &
                                (df["make"].astype(str).str.strip().str.lower() == new_make.lower()) &
                                (df["fuel_type"].str.strip().str.lower() == "electric"), "number"] = new_number

                                print("Record updated successfully.")
                                
                            #cancel operation
                            else:
                                print("Update cancelled.")
                #Save the dated data set into the CSV file
                elif choice == 7:
                    save_filename = input("Enter filename to save: ").strip()
                    #Choose which file to update in include .csv if not typed.
                    if not save_filename.endswith(".csv"):
                        save_filename += ".csv"
                    #Save to the CSV file without row indec
                    df.to_csv(save_filename, index=False)
                    #Dispay confirmation messafe after saving
                    print("Dataset saved successfully")
                    print("Saved as:", save_filename)
        #Exit program
        elif choice == 8:
            print('Exiting the program... Thank you for using the Smart EV Adoption Analytics System! 😊')
        #if any other option eg 9, a prompt will be displayed for invalid entry
        else:
            print('Invalid option. Please try again.')

main()
