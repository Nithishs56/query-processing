# Query processing
40 Python experiments using pandas, NumPy and Matplotlib.

The stock file contains [GOOG records from Plotly](https://raw.githubusercontent.com/plotly/datasets/master/all_stocks_5yr.csv) for October 2016. Experiment 19 uses the [W3resource world alcohol sample](https://www.w3resource.com/python-exercises/pandas/filter/world_alcohol.csv). Other inputs are illustrative classroom examples. Experiment 2 counts distinct job IDs. Experiment 14 replaces blank and placeholder text with missing values.

## Run the programs

Open `Query_Processing.ipynb` in Google Colab and run the first code cell to create the data files. All outputs are included.

For local use, run these commands **from the repository root** with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python exp_01/program.py
```

Change 01 to the experiment number. Scripts 10–12 save the styled table as `styled.html` when run outside a notebook. Open it before running the next styling script. Charts open in a Matplotlib window with a graphical backend.

## Experiment index

No. | Experiment | Code | Input | Output
---|---|---|---|---
01 | Distinct department IDs | [Python](exp_01/program.py) | [Input](exp_01/input.png) | [Output](exp_01/output.png)
02 | Employees with two or more distinct past jobs | [Python](exp_02/program.py) | [Input](exp_02/input.png) | [Output](exp_02/output.png)
03 | Job details by descending title | [Python](exp_03/program.py) | [Input](exp_03/input.png) | [Output](exp_03/output.png)
04 | Alphabet closing prices | [Python](exp_04/program.py) | [Input](exp_04/input.png) | [Output](exp_04/output.png)
05 | Alphabet trading volume | [Python](exp_05/program.py) | [Input](exp_05/input.png) | [Output](exp_05/output.png)
06 | Alphabet volume versus closing price | [Python](exp_06/program.py) | [Input](exp_06/input.png) | [Output](exp_06/output.png)
07 | Minimum and maximum sales by item | [Python](exp_07/program.py) | [Input](exp_07/input.png) | [Output](exp_07/output.png)
08 | Total units sold by item | [Python](exp_08/program.py) | [Input](exp_08/input.png) | [Output](exp_08/output.png)
09 | Sales by region, manager and salesperson | [Python](exp_09/program.py) | [Input](exp_09/input.png) | [Output](exp_09/output.png)
10 | Negative values in red and positives in black | [Python](exp_10/program.py) | [Input](exp_10/input.png) | [Output](exp_10/output.png)
11 | Highlight missing values | [Python](exp_11/program.py) | [Input](exp_11/input.png) | [Output](exp_11/output.png)
12 | Yellow text on a black background | [Python](exp_12/program.py) | [Input](exp_12/input.png) | [Output](exp_12/output.png)
13 | Detect missing cells with True and False | [Python](exp_13/program.py) | [Input](exp_13/input.png) | [Output](exp_13/output.png)
14 | Replace uninformative entries with missing values | [Python](exp_14/program.py) | [Input](exp_14/input.png) | [Output](exp_14/output.png)
15 | Rows with at least two missing values | [Python](exp_15/program.py) | [Input](exp_15/input.png) | [Output](exp_15/output.png)
16 | Groups by school code and GroupBy type | [Python](exp_16/program.py) | [Input](exp_16/input.png) | [Output](exp_16/output.png)
17 | Mean, minimum and maximum age per school | [Python](exp_17/program.py) | [Input](exp_17/input.png) | [Output](exp_17/output.png)
18 | Groups by school code and class | [Python](exp_18/program.py) | [Input](exp_18/input.png) | [Output](exp_18/output.png)
19 | World alcohol consumption dataset dimensions | [Python](exp_19/program.py) | [Input](exp_19/input.png) | [Output](exp_19/output.png)
20 | Find the first index of a substring | [Python](exp_20/program.py) | [Input](exp_20/input.png) | [Output](exp_20/output.png)
21 | Swap uppercase and lowercase characters | [Python](exp_21/program.py) | [Input](exp_21/input.png) | [Output](exp_21/output.png)
22 | Distance over time | [Python](exp_22/program.py) | [Input](exp_22/input.png) | [Output](exp_22/output.png)
23 | Coordinates from a text file | [Python](exp_23/program.py) | [Input](exp_23/input.png) | [Output](exp_23/output.png)
24 | Alphabet stock trends in October 2016 | [Python](exp_24/program.py) | [Input](exp_24/input.png) | [Output](exp_24/output.png)
25 | Two teams across five rounds | [Python](exp_25/program.py) | [Input](exp_25/input.png) | [Output](exp_25/output.png)
26 | Independent plots in one figure | [Python](exp_26/program.py) | [Input](exp_26/input.png) | [Output](exp_26/output.png)
27 | Programming language popularity | [Python](exp_27/program.py) | [Input](exp_27/input.png) | [Output](exp_27/output.png)
28 | Language popularity in horizontal bars | [Python](exp_28/program.py) | [Input](exp_28/input.png) | [Output](exp_28/output.png)
29 | A different color for each language | [Python](exp_29/program.py) | [Input](exp_29/input.png) | [Output](exp_29/output.png)
30 | Stacked bars with error bars | [Python](exp_30/program.py) | [Input](exp_30/input.png) | [Output](exp_30/output.png)
31 | Scatter plot | [Python](exp_31/program.py) | [Input](exp_31/input.png) | [Output](exp_31/output.png)
32 | Scatter plot with empty circles | [Python](exp_32/program.py) | [Input](exp_32/input.png) | [Output](exp_32/output.png)
33 | Hollow markers around a circle | [Python](exp_33/program.py) | [Input](exp_33/input.png) | [Output](exp_33/output.png)
34 | Random bubbles with variable sizes | [Python](exp_34/program.py) | [Input](exp_34/input.png) | [Output](exp_34/output.png)
35 | Mathematics versus science scores | [Python](exp_35/program.py) | [Input](exp_35/input.png) | [Output](exp_35/output.png)
36 | Height and weight across three groups | [Python](exp_36/program.py) | [Input](exp_36/input.png) | [Output](exp_36/output.png)
37 | Create a DataFrame from a dictionary | [Python](exp_37/program.py) | [Input](exp_37/input.png) | [Output](exp_37/output.png)
38 | Assign explicit row labels | [Python](exp_38/program.py) | [Input](exp_38/input.png) | [Output](exp_38/output.png)
39 | Extract the first three rows | [Python](exp_39/program.py) | [Input](exp_39/input.png) | [Output](exp_39/output.png)
40 | Select name and score columns | [Python](exp_40/program.py) | [Input](exp_40/input.png) | [Output](exp_40/output.png)
