# Sales Data Analysis

Object-oriented Python coursework for loading, cleaning, summarizing and plotting a month of sample sales records. This is an adapted version of the supplied academic script.

Missing sales are filled with zero as an exercise assumption; real business data would require checking whether missing means no sales or unavailable records.

```bash
pip install pandas matplotlib
python sales_analysis.py
```

The script prints total and average sales and generates a trend chart. Sample data is illustrative.

## Results preview
![Daily sales from sample CSV](results/sales_trend.svg)

The sample data totals 10,377.71 across 30 days (missing values treated as zero).
