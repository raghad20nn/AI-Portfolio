# GlowUp — Beauty Salon Website & Data Analytics

Academic project combining a nine-page beauty salon website and an independent Python data analytics component. Both are included in this project folder.

## Website design

The website uses HTML, CSS and JavaScript with the original pink visual style. Pages include Home, About, Gallery, Services, Pricing, Booking, Blog, FAQ and Login.

![GlowUp homepage — rendered website](website/screenshots/index.jpg)

![Services page — rendered website](website/screenshots/services.jpg)

![Booking page — rendered website](website/screenshots/booking.jpg)

[Website source](website/) · [Home page HTML](website/index.html)

To preview locally, clone the repository and open `website/index.html` in a browser. All nine pages were rendered in Chromium with local image assets; no broken image elements or JavaScript page errors were observed in the rendering check. The login and appointment forms are demonstration interfaces only: no authentication service, booking backend or live database is connected. No real personal information should be entered. Demo submission messages were clarified; image assets were resized and metadata removed. The supplied image assets' redistribution rights have not been independently established; verify rights before reuse.

## Data analytics

- [Python source](analytics/salon_analysis_english.py)
- [Jupyter notebook](analytics/Salon_Analytics.ipynb)
- [Sample CSV](analytics/salon_data_english.csv)
- [Documentation](analytics/project_documentation_english.md)
- [Validation checklist](analytics/validation_checklist_english.md)

Run from the analytics directory:

```bash
pip install -r requirements.txt
python salon_analysis_english.py
```

Tested with 36 illustrative sample records: total revenue $35,050; average daily revenue $2,336.67; 226 service visits. The website and analytics are not connected to a live database or backend.

## Analytics results

![Original daily revenue trend](analytics/results/original_revenue_trend.png)

![Original service distribution](analytics/results/original_service_distribution.png)

[Daily customer trend](analytics/results/original_customer_trend.png) · [Service popularity pie chart](analytics/results/original_service_popularity_pie.png)

These are resized original coursework charts for illustrative sample data, not real salon financial results.
