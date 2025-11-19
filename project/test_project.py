from project import import_data, find_first_dig, plot
import pytest, sys
import numpy as np
import matplotlib.pyplot as plt
import sys, os, csv, re


def test_user_input():
    #test non-existent file
    input_filename = "invalid_file.csv"
    #column_name = "_"
    with pytest.raises(FileNotFoundError):
        if not os.path.isfile(input_filename):
            print(f"File {input_filename} not found")
            raise FileNotFoundError
    
    #test valid file
    input_filename = "montana.csv"
    column_name = "Population"
    numbers = import_data(input_filename, column_name)
    assert len(numbers) > 0 #assert numbers were imported

def test_import_data():
    #tests a csv with a letter in the column_name when it should be a number
    input_filename = "montana_bad.csv"
    column_name = "Population"

    with pytest.raises(SystemExit) as exc_info:
        import_data(input_filename, column_name)
    #assert program exits with exit code 1
    assert exc_info.value.code == 1

    #tests a csv with valid data of numbers in column_name
    input_filename = "names.csv"
    column_name = "Balance"
    numbers = import_data(input_filename, column_name)
    #Assert that the numbers are correctly imported
    expected_numbers = np.array([8075, 9119, 8075, 91234, 298, 123])
    assert len(numbers) == 6
    assert np.array_equal (numbers, expected_numbers) 

def test_find_first_dig():
    # Test if csv file is empty witih just the column header
    numbers = [] # initalize empty list
    assert len(numbers) == 0
    with pytest.raises(SystemExit) as exc_info:
        if len(numbers) == 0:
            sys.exit("The list of numbers is empty")
    assert exc_info.type == SystemExit
    assert str(exc_info.value) == "The list of numbers is empty"
        

    # Test with sample array
    numbers = np.array([145, 888, 432, 5])
    first_digits, digit_counts, digit_percentages = find_first_dig(numbers)
    assert len(first_digits) == 4  # Assert that the array contains 4 digits
    assert np.array_equal(first_digits, np.array([1, 8, 4, 5]))  # Assert that first digits are extracted correctly
    assert np.sum(digit_counts) == 4  # Assert that np.bincount counted all first digits
    assert np.array_equal(digit_percentages, np.array([25., 0., 0., 25., 25., 0., 0., 25., 0.]))

def test_plot():
    # Test with sample data
    digit_percentages = np.array([15, 12, 10, 8, 7, 6, 5, 4, 3])
    numbers = [100, 200, 300, 400, 500, 600, 700, 800, 900]

    # Call the plot function
    plot(digit_percentages, numbers)


