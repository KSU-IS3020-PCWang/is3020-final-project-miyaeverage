# IS 3020 Final Project

## Student and Project Information

- Student name: Miya Everage
- GitHub username: miyaeverage and miyaeverage-lang
- Project title: Volleyball Statistic Tracker
- Application purpose: This application's purpose is to give coaches an easy solution for storing and accessing stats. It allows coaches to enter player statistics to make better informed decisions.

## How to Run the Application

The application was developed and tested using Python 3.9.6. It uses the built-in csv and os modules, so no additional packages are required. 
The main application file is "main.py" with player statistics stored in "data/volleyball_stats.csv".
To run the application, first, download or clone the GitHub repository. Then, open the project folder in Pycharm and configure the interpreter.
Next, open the main.py file and right click to select Run. From there, use the numbered menu options in the Run console to interact with the application.

## Major Features

The major user facing functions include adding new players using their name and jersey number, entering individual player statistics,
viewing player statistics, updating player stats, calculating hitting percentages, viewing the team roster, and saving player stats
to a CSV file.

## Python Concepts Used

This application uses functions to organize different tasks into sections of code. Each menu item has its own function.
The application also uses several helper functions such as, player searches, input validation and file handling.
The application uses collections by utilizing a list to store all players and a dictionary to represent each player.
The application uses conditionals through if, elif and else statements. The application uses loops in multiple spots
such as the main menu to repeatedly request input.
Exception handling is incorporated into the application through the use of try and except statements that handle errors such as invalid input.

## Data Files

The application uses "data/volleyball_stats.csv" to store all player info and stats. The different fields include name,
number, kills, errors, attempts, aces, and digs. 

## Testing Summary

The application was tested through the following scenarios:
- Adding new players
- Entering and viewing player stats
- Updating existing stats
- Calculating hitting percentage
- Viewing empty and filled in team roster
- Rejecting duplicate jersey numbers
- Rejecting empty player names
- Processing non-numerical and negative input
- Searching for existing players
- Invalid menu selections
- Saving and reloading
- Invalid CSV data

## AI Use

The most important AI-assisted improvements include:
- Improving numerical input validation
- Preventing duplicate jersey numbers and empty player names
- Validating proper entry of attempts in relation to kills and errors(Has to be greater than sum of both)
- Improving CSV file handling and exception handling
- Adding a team roster
