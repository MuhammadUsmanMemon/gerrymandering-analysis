# Gerrymandering Analysis

A Python program built for CSC-201 (Project 2) that analyzes congressional election results for a state chosen by the user. It displays vote totals by district, calculates the efficiency gap, and reports whether the results show evidence of gerrymandering.

## What it does
1. Asks the user which state to look up.
2. Reads that state's district-level vote totals from `districts.txt`.
3. Prints a table of Democratic and Republican votes and surplus (wasted) votes for each district.
4. Calculates the efficiency gap from the total surplus votes.
5. Reports whether the gap points to gerrymandering and, if so, which party benefited and how many congressional seats it was worth.
6. Draws a stacked bar chart showing each district's vote split (blue for Democratic, red for Republican).

## How it works
- A district's winning party needs more than half of the votes; any votes beyond that are surplus, and all of the losing party's votes are surplus.
- The efficiency gap is the difference between the parties' total surplus votes divided by the total votes cast.
- A gap of 8% or more is treated as evidence of gerrymandering.
- The calculation is only done for states with at least 3 districts.

## Project structure
- `gerrymandering.py` - main program
- `districts.txt` - election data by state and district
- `graphics2.py` - graphics library used to draw the bar chart

## How to run
1. Install Python 3.
2. Download or clone this repository.
3. Keep all files in the same folder.
4. Run:

   python gerrymandering.py

5. Type a state name when prompted. Click the chart window to close it.

## Tools used
Python, file input/output, string processing, and a graphics library for data visualization.

## What I learned
- Reading and parsing data from a text file
- Performing calculations on real-world data
- Formatting output into aligned tables
- Visualizing data with a stacked bar chart

*Created for CSC-201.*
