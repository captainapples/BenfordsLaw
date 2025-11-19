# Benford's Law Checker
## Video Demo:  <https://youtu.be/VBU1PkoCyTc>
## Summary:

For my **[CS-50P Project](https://cs50.harvard.edu/python/2022/project/)**, I created a Python program that takes a csv file input from the user and checks how closely it coorelates to ***[Benford's Law](https://en.wikipedia.org/wiki/Benford%27s_law)***. Benford's Law describes the relative frequency distribution for leading digits in many naturally-occuring data sets. This law stats that the leading digit is likely to be small with approximately 30% of numbers starting with 1, 17% starting with 2, ..., and only 4.5% starting with 9. If the leading digits of 1-9 had an equal probability, they'd each occur 11.1% of the time; however, this isn't the case for many naturally-occurring data sets including the populations of cities, stock prices, river lengths, accounting record, tax returns, election data, the number of friends we have, etc. The leading digts in such naturally-occuring data sets have the following distribution log10(1+1/d):

![Benford's Law](sample_benford_pic.jpg)

Benford's Law generally applies to data that follows these guidelines:
- Quantitative data.
- Data that's measured rather than assigned.
- Ranges over orders of magnitudes.
- Not artificially restricted by minimums or maximums.
- Mixed populations.
- Data with an exponential growth or decay

This program reads a csv file input from the user and plots a line graph of the percent of each leading digit of every number in that column from the csv file and overlays it over a bar graph of Benford's Law to provide a visual correlation between them. The output looks like this (data: population of all US Cities, 2016):

![US Cities Population 2016](US_cities_2016.png)


## Detailed Description:
User inputs a csv filename. *User_input function* checks if the file exists; if true, then it forwards the filename to the *import_data* function where user inputs the *column_name* (header) where the data to be analyzed resides. DictReader is used to append all numbers in the column to a list, *numbers*. I chose a list as the data structure for the fast performance of appneding elmeents. I then convert the list to a numpy array for faster performance of operations on elements of an array vs a list.

I send this array *numbers* to the function *find_first_dig* where I create an array *first_digits* of the first digit of all the numbers. With scaleability in mind, I used np.vectorize for faster performance on large data sets vs list comprehensions. For smaller data sets, a list comprehension could be used instead for faster performance. So something like *first_digits = np.array(map(lambda x: int(str(x)[0}), numbers])* could replace my vectorize if used exclusively on small data sets. I use an *np.bincount* to
count the # of occurrences of each digit 1-9 and assigned to the array *digit_counts*. *digit_percentages* is the % of each digit 1-9 from sum of all the numbers. I'm utilizing numpy broadcasting over explicit loops for faster performance (implemented using C by numpy) and readability esp on larger data sets with *digit_percentages = (digit_counts[1:] / len(first_digits)) * 100*. digit_counts is an array of shape (9,) that auto expands scalar len(first_digits) to 9 elements so it can calculate the % of each digit vs using explicit loops.

I create an explicit interface with the *plot* function. A bar graph is created representing Benford's Law. The X-Axis is the leading digit 1-9; the Y-Axis is the percentage of each leading digit vs the sum of all the numbers. A line graph overlays the bar chart representing the data from the csv file input from the user. Comparing the line graph and bar chart provides a visual aid in seeing how closely the user's data correlates to Benford's Law. A footnote is also created at the bottom of the generated graph showing how many numbers were counted
in the csv file. If the number is less than 500, then the program notes that the sample size might be too small to see if it indeed satisfies Benford's Law. Although many data scientists consider a min of 500-1000 numbers to test Benford's Law (depending on the scenario), it is somewhat of an arbitray number and is merely a suggestion.


### Acknowledgements:
I'd like to thank David Malan **@dmalan** and his entire team for making such an incredible course accessible to so many people!

### Further Reading
- [Benford's Law Wiki](https://en.wikipedia.org/wiki/Benford%27s_law)
- [What is Benford's Law](https://www.ams.org/publications/journals/notices/201702/rnoti-p132.pdf)
- [Scientific American article](https://www.scientificamerican.com/article/what-is-benfords-law-why-this-unexpected-pattern-of-numbers-is-everywhere/)
- [Benford's Law in Statistical Physics (Cornell)](https://arxiv.org/abs/1005.0660)
- [Benford's Law: Theory and Applications (Princeton Univ Press)](https://press.princeton.edu/books/hardcover/9780691147611/benfords-law)

### Possible Changes:
I could also check user input with an endswith() to see if the user wants to input a txt file or another format to search for numbers instead. I can also pull numbers from any source (ie. websites, databaases, etc) with small changes.

### Libraries Used
- numpy
- matplotlib
