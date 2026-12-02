# GlowUp — Beauty Salon Website & Data Analytics

An academic beauty salon portfolio project combining a static multi-page website with an independent Python analytics component. The two components are not connected to a live database or backend.

## Analytics
- [Python source](analytics/salon_analysis_english.py)
- [Sample CSV](analytics/salon_data_english.csv)
- [Documentation](analytics/project_documentation_english.md)
- [Validation checklist](analytics/validation_checklist_english.md)

Run from the analytics directory:

```bash
pip install pandas numpy matplotlib
python salon_analysis_english.py
```

Tested with 36 sample records: total revenue $35,050; average daily revenue $2,336.67; 226 service visits. Four charts are generated locally. These are illustrative sample data, not real salon financial results.

## Website
The original static HTML coursework includes home, services, pricing, booking, gallery, blog, login, FAQ and about pages. Website source and image assets are pending upload. No working authentication, booking backend or live integration is claimed. Confirm image usage rights before public release.

## Results preview
![Sample revenue by service](analytics/results/service_revenue.svg)

Calculated from the 36 published sample records.

## Original analytics output images

![Original daily revenue trend](analytics/results/original_revenue_trend.png)

![Original service distribution](analytics/results/original_service_distribution.png)

[Daily customer trend](analytics/results/original_customer_trend.png) · [Service popularity pie chart](analytics/results/original_service_popularity_pie.png)

These are resized original coursework charts for illustrative sample data.
