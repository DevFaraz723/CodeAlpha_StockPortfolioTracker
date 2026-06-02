# Stock Portfolio Tracker

## Description

The Stock Portfolio Tracker is a Python application that helps users calculate the total value of their stock investments. Users can enter stock symbols and quantities, and the program calculates the investment value using predefined stock prices.

## Features

* Accepts stock symbols and quantities from the user
* Uses predefined stock prices
* Calculates individual and total investment values
* Displays a portfolio summary
* Saves results to a text file (`portfolio.txt`)
* Handles invalid stock symbols and input errors

## Technologies Used

* Python

## Concepts Used

* Dictionary
* Lists
* Loops
* Conditional Statements
* Input and Output
* File Handling
* Exception Handling

## Stock Prices

| Stock Symbol | Price ($) |
| ------------ | --------- |
| AAPL         | 180       |
| TSLA         | 250       |
| GOOGL        | 150       |
| MSFT         | 420       |
| AMZN         | 190       |

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the program:

python stock_portfolio_tracker.py

4. Enter stock symbols and quantities.
5. Type `done` to finish.
6. The portfolio summary will be displayed and saved in `portfolio.txt`.

## Example

Input:

AAPL
2

TSLA
3

done

Output:

AAPL | Price: $180 | Quantity: 2 | Value: $360

TSLA | Price: $250 | Quantity: 3 | Value: $750

Total Investment Value: $1110

## Output File

The program automatically creates a file named `portfolio.txt` containing the portfolio summary and total investment value.

## Author

Developed as part of the CodeAlpha Python Programming Internship.
