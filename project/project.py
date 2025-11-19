import numpy as np
import csv, re
import matplotlib.pyplot as plt
import sys, os

def main():
    user_input()

def user_input():
    #function just vereifies file name exists and passes user input (input_filename, column_name) to import_data
    input_filename = input("Welcome to Benford's Law Checker! Enter the file name of the csv file for me to check: ")
    #check if filename exists
    while True:
        try:
            if not os.path.isfile(input_filename):
                print(f"File {input_filename} not found")
                raise FileNotFoundError
            break # File not found; exit loop
        except FileNotFoundError:
            input_filename = input("Please enter the file name of the CSV file: ")
    
    column_name = input("Enter column name of numbers: ")
    import_data(input_filename, column_name)

def import_data(input_filename, column_name):
    numbers = [] #create list initially for fast append operations
    
    #Open file and append all the numbers in column_name to the list numbers
    while True:
        with open(input_filename, "r") as file:
            reader = csv.DictReader(file)
            if column_name in reader.fieldnames:
                for row in reader:
                    try:
                        if row[column_name]:
                            number = float(row[column_name].replace(",", ""))
                            if number not in (0, 0.0):
                                numbers.append(number)
                    except ValueError as e:
                        print("An entry in the column you specified isn't a number")
                        sys.exit(1)
                break
            else:
                column_name = input(f"Column name {column_name} not found in the CSV file, please try again: ")
                
    #convert numbers list into an array for faster performance of operations on large data
    numbers = np.array(numbers)
    find_first_dig(numbers)

    return numbers #return numbers back to main for pytest to test on numbers and functionality of valid filename

def find_first_dig(numbers):
    """""
    take list of #s and create a new array first_digits--an array of the first digit of all numbers. np.vectrorize was used to better handle large data sets vs
    a list comprhension. first_digits = np.array(map(lambda x: int(str(x)[0]), numbers)) uses a map for better performance on small data sets, 
    so one could alter this part depending on the size of user data sets
    """
    if len(numbers) == 0:
        sys.exit("The list of numbers is empty")
            
    try:
        vfunc = np.vectorize(lambda x: int(str(x)[0]))
        first_digits = vfunc(numbers)
        
        #count occurrences of each digit
        digit_counts = np.bincount(first_digits, minlength=10)
        print("Numbers found: ", len(numbers))
        
        #calculate %s of each digit using numpy broadcasting for performance over using explicit loops and lists
        digit_percentages = (digit_counts[1:] / len(first_digits)) * 100
        plot(digit_percentages, numbers)
    except Exception as e:
        print(f"An error occured: {e}")
    
    return first_digits, digit_counts, digit_percentages #returns first_digits back to main for pytest to test on first_digits

def plot(digit_percentages, numbers):
    try:
        digits = np.arange(1,10) # initializes an array of the digits [1-9]
        fig, ax = plt.subplots(figsize=(12,10)) # creates an explicit figure and axes with a decent fig size
        
        #bar graph of user input data
        ax.bar(digits, digit_percentages) 
        ax.plot(digits, digit_percentages, "r", label = "Your Data") #line graph of user data in red
        ax.set_xlabel("Leading Digits") 
        ax.set_ylabel("Frequency % of Leading Digit")
        ax.set_title("Your Data's Correlation to Benford's Law")
        ax.set_xticks(digits) #sets the x-tick locations
        ax.set_xticklabels(digits) #sests the x-tick labels
        
        #label digit_percentage values above each bar where i = index and v = digit_percentage
        for i, v in enumerate(digit_percentages):
            plt.text(i + 0.8, v + 0.5, str(round(v, 1)), color = "red", fontweight = "bold") 
        
        #create line graph on top of bar chart of theoretical Benford's Law percentages
        benfords_percentages = np.array([round(np.log10(1 + 1 / d) * 100, 3) for d in digits]) # benford % formula applied to each digit in the digits array
        ax.plot(digits, benfords_percentages, "go-", label = "Benford\'s Law") # plot line graph of benford's law in green with circles
        
        #checks if user's data is greater or less than 500, whhich is usually a min threshold size to apply Benford's Law
        if len(numbers) < 500:
            footer_text = f"*Your data contains only {len(numbers)} numbers, which might be too small of a sample size to apply Benford\'s Law, but it depends on the scenario"
        else:
            footer_text = f"Your data contains {len(numbers)} numbers, which might be high enough to apply Benford's Law. Benford\'s Law works best at higher orders of magnitude"
        plt.figtext(0.5, 0.01, footer_text, horizontalalignment = "center", fontsize = 9, color = "magenta")
        
        ax.legend() #creates legend
        plt.show() #generates plot graph to view
    except Exception as e:
        print(f"An error occured when trying to plot graph: {e}")

if __name__ == "__main__":
    main()
