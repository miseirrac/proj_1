import pandas as pd

# to print preview (first 5 and last 5 data)
# print(df)

# To let pandas access the excel file
# df = pd.read_csv("AnnualCarPopulationbyMake.csv")

# To print entire excel file
# print(df.to_string())

# print without index column
# print(df.to_string(index=False)

# SELECTION BY COLUMN #
# print(df["year"].to_string())
# print(df["make"].to_string())
# print(df["fuel_type"].to_string())
# print(df["number"].to_string())
# print(df[["year", "make", "fuel_type", "number"]].to_string()) #to display entire data

# SELECTION BY ROWS
# print(df.loc[0])

# OPTION 1 EXAMPLE:
# filename = input("enter file")

# try:
# df = pd.read_csv(filename)
# except FileNotFoundError:
# print("dataset not found)

# print("\n Dataset loaded successfully")
# print(f"Total records: {len(df)}")

# ===========

# To add new column
# df["new column name here"] = ["values under the new column must be in order, by rows"]

# To add new rows
# new_rows = pd.dataFrame([{"year": XXXX, "make": BRAND, "fuel_type": ABCD, "number": 1234},
# {"year": XXXX, "make": BRAND, "fuel_type": ABCD, "number": 1234}])
# df = pd.concat([df, new_row])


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


# def load_dataset(load_all):
# print(df.to_string())


def main():
    # The choice variable controls the loop and
    # holds the user's menu choice.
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
            new_filename = str(input("Enter CSV file name: "))
            if not new_filename.endswith(".csv"):
                new_filename += ".csv"

            try:
                new_df = pd.read_csv(new_filename)
                df = new_df
                filename = new_filename
                print("\nDataset loaded successfully")
                print(f"Total records: {len(df)}")

            except FileNotFoundError:
                print("Dataset not found")



        elif choice in [2, 3, 4, 5, 6, 7]:

            if df is None:
                print("Please load the dataset first.")

            else:
                print(f"Using current dataset: {filename}")

                if choice == 2:
                    ev_records = df[df["fuel_type"] == "Electric"]
                    print(ev_records.to_string(index=False))
                elif choice == 3:  # Display highest EV population
                    electric_cars = df[df['fuel_type'] == 'Electric']
                    # Find the row with the highest number
                    highest_ev = electric_cars.loc[electric_cars['number'].idxmax()]

                    # Display the result
                    print("\n===== HIGHEST ELECTRIC VEHICLE POPULATION =====")
                    print("Year:", highest_ev['year'])

                    print("Fuel Type:", highest_ev['fuel_type'])
                    print("Number:", highest_ev['number'])

                elif choice == 4:  # Display Lowest EV population
                    electric_cars = df[df['fuel_type'] == 'Electric']
                    lowest_ev = electric_cars.loc[electric_cars['number'].idxmin()]

                    print("\n===== LOWEST ELECTRIC VEHICLE POPULATION =====")
                    print("Year:", lowest_ev['year'])

                    print("Fuel Type:", lowest_ev['fuel_type'])
                    print("Number:", lowest_ev['number'])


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


#elif choice == 6:  # Update EV Population

#   new_year = input('Enter the year: ')

#   new_make = str(input('Enter the make: '))

#  new_fueltype = input('Enter the fuel type: ')

# if new_fueltype.lower() in ('electric', 'petrol'):

# Only allowing these fuel types

# valid_fueltypes = ['electric', 'petrol']

# if new_fueltype.lower() in valid_fueltypes:
# confirming input data

#   print(f"Confirm New Record: {new_year}, {new_make}, {new_fueltype}")

#  new_number = int(input('Enter the population:'))

# Ensure number is not negative

# if new_number < 0:

#   print('Population cannot be negative')

# else:

#   print('Please enter a valid fuel type')

# elif choice == 7:  #(Save updated Dataset)

#

# matching_re[df.index == new_make) & (df['year'] == int(new_year)) & (
#           df['fuel_type'].str.lower() == new_fueltype.lower())]

# if matching_record.empty:

#   print('Record not found')

# else:

#   print('Current population:'.matching_record['number'].values[0])

# confirm = input('Update this record:(Yes/No): ')

# if confirm.lower() == 'yes':
#   df.loc[(df.index == new_make) & (df['year'] == int(new_year)) & df[
#      '(dfuel_type'].str.lower() == new_fueltype.lower()), 'number'] = new_number

# print('Record updated successfully!')

# else:

# print('Update cancelled.')

# else:

# print('Please enter a valid fuel type.')

# Option 7 : save the updated data set

# elif choice == 7:

# update to excel

#    df.to_excel("AnnualCarPopulationNew.xlsx")

# inform that data has been updated

#   print("Data set has been updated!")

# Option 8 : Exit programme

# elif choice == 8:

# print('Exiting the program. . .')

# If user did not select any of the available option, error will be prompted

#  else:

# print('Error: invalid selection.')

main()