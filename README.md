# CodeAlpha_StockPortfolioTracker

A simple Stock Portfolio Tracker built in Python as part of the **CodeAlpha Python Programming Internship**.

## 📌 Description
This program calculates the total investment value based on stock names and quantities entered by the user, using a **hardcoded dictionary** of stock prices. It displays a summary breakdown and can optionally save the result to a `.txt` file.

## 🎯 Key Concepts Used
- Dictionaries
- Input/output handling
- Basic arithmetic (price × quantity, totals)
- File handling (writing to `.txt`)

## 🚀 How to Run
1. Clone this repository:
   ```
   git clone https://github.com/YOUR_USERNAME/CodeAlpha_StockPortfolioTracker.git
   cd CodeAlpha_StockPortfolioTracker
   ```
2. Run the script:
   ```
   python stock_tracker.py
   ```
3. Enter stock names (from the available list shown) and quantities. Type `done` when finished.
4. Choose whether to save the summary to a file.

## 💬 Example Usage
```
Available stocks and their prices:
  AAPL: 180
  TSLA: 250
  GOOGL: 140
  AMZN: 145
  MSFT: 410
  INFY: 1500
  TCS: 3800

Enter stock name (or 'done' to finish): AAPL
Enter quantity of AAPL: 10
Added 10 share(s) of AAPL.

Enter stock name (or 'done' to finish): TSLA
Enter quantity of TSLA: 5
Added 5 share(s) of TSLA.

Enter stock name (or 'done' to finish): done

=============================================
Stock     Qty     Price     Value
=============================================
AAPL      10      180       1800
TSLA      5       250       1250
=============================================
Total Investment Value: 3050
=============================================

Save this summary to a file? (y/n): y
Summary saved to 'investment_summary.txt'
```

## 📝 Notes
- Stock prices are fixed in the code (not live/real-time).
- You can edit the `STOCK_PRICES` dictionary in `stock_tracker.py` to add or change stocks.

## 🔮 Possible Improvements
- Save summary as `.csv` instead of `.txt`
- Load stock prices from an external file instead of hardcoding
- Add a GUI using `tkinter`

## 👤 Author
Shashank Singh — B.Tech CSE (AI), CodeAlpha Python Programming Intern
