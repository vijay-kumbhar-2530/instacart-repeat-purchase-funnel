# instacart-repeat-purchase-funnel
"Funnel and drop-off analysis of Instacart customer orders using pandas and matplotlib"
# Instacart Repeat-Purchase Funnel Analysis

## Business question
How many customers keep ordering, where do they stop coming back, and do customers who reorder quickly stay longer?

## Tools
Python, pandas, matplotlib

## Data
[Instacart Market Basket Analysis](https://www.kaggle.com/c/instacart-market-basket-analysis) (Kaggle).
Download `orders.csv` and place it in the same folder as the script. The data file is not included in this repository.

## How to run
```
pip install pandas matplotlib
python instacart_funnel_analysis.py
```

## What the code does
1. Loads the orders file.
2. Counts how many orders each customer placed.
3. Builds a funnel: how many customers reached order 4, 5, 6, 8, 10, 15, 20 and 30.
4. Draws the funnel chart.
5. Compares customers who placed their 2nd order within 7 days against those who took longer.

## Key findings
*(Run the code, then replace these lines with your real numbers.)*
- X% of customers who reached order 4 also reached order 10.
- The biggest drop-off happens between order __ and order __.
- Customers who reordered within 7 days were X% likely to reach 10 orders, compared with X% for slower customers.

## Recommendation
*(Write 1-2 lines based on your findings. Example: send a reminder offer within 7 days of a customer's first order.)*

## Charts
![Funnel](funnel.png)
![Fast vs slow](fast_vs_slow.png)
