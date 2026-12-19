# CodeAlpha_StockPortfolioTracker

A simple stock portfolio tracker built in Python as part of the CodeAlpha Python Programming Internship (Task 2).

## Features
- Uses a hardcoded dictionary of stock prices (AAPL, TSLA, GOOGL, MSFT, AMZN)
- User enters stock names and quantities
- Calculates the value of each holding and the total investment
- Optionally saves the summary to `portfolio.txt`
- Handles invalid stock names and invalid quantities

## Concepts Used
Dictionaries, input/output, basic arithmetic, file handling, loops, exception handling

## How to Run
1. Make sure Python 3 is installed.
2. Run:
   ```bash
   python task2_stock_tracker.py
   ```
3. Enter a stock name and quantity, repeat as needed, then type `done`.

## Example
```
Stock name: AAPL
Quantity: 2
Stock name: TSLA
Quantity: 1
Stock name: done

AAPL     2 x $180 = $360
TSLA     1 x $250 = $250
Total investment value: $610
```

## Author
Krishna | CodeAlpha Python Programming Intern
