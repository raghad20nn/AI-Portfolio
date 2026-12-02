# Beauty Salon Data Analysis Project

## Objective
This project aims to analyze beauty salon data using Python libraries: NumPy, Pandas, and Matplotlib. It implements an object-oriented approach using inheritance to create a structured codebase that performs data loading, analysis, and visualization.

## Requirements

### 1. Data Preparation
- A CSV file named `salon_data_english.csv` has been created with the following columns:
  - Date: The date of the service (format: YYYY-MM-DD).
  - Service_Type: Type of service provided (e.g., Haircut, Hair Coloring, Hair Styling, Makeup, Nail Care).
  - Price: Cost of the service.
  - Customers: Number of customers who received this service on this day.
  - Revenue: Total revenue (Price × Customers).
- The file has been populated with more than 30 sample data entries.

### 2. Class Structure

#### Base Class `DataHandler`
- Initializes with the file path of the CSV file.
- Contains a method `load_data()` to load the data into a Pandas DataFrame.
- Contains `preprocess_data()` to handle missing values (e.g., filling with zeros).

#### Derived Class `SalonDataAnalyzer`
- Inherits from `DataHandler`.
- Contains methods:
  - `total_revenue()`: Returns the total revenue.
  - `average_revenue()`: Returns the average daily revenue.
  - `revenue_trend()`: Returns a DataFrame showing total revenue grouped by date.
  - `service_popularity()`: Analyzes the popularity of different services.
  - `customer_count()`: Returns the total number of customers.
  - `average_service_price()`: Returns the average price of each service.

#### Class `SalonVisualizer`
- Initializes with an instance of `SalonDataAnalyzer`.
- Contains methods:
  - `plot_revenue_trend()`: Visualizes revenue trend.
  - `plot_service_distribution()`: Visualizes service distribution.
  - `plot_customer_trend()`: Visualizes customer trend.
  - `plot_service_popularity_pie()`: Visualizes service popularity using a pie chart.

### 3. Execution
In the `__main__` block:
- Create an instance of `SalonDataAnalyzer`.
- Call the `preprocess_data()` method.
- Print basic statistics (total revenue, average revenue, total customer count).
- Print most popular services.
- Create an instance of `SalonVisualizer` and call visualization methods.

## Code Explanation

### Importing Libraries
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```

We import the necessary libraries for data handling and visualization.

### Class `DataHandler`
```python
class DataHandler:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None
    
    def load_data(self):
        try:
            self.data = pd.read_csv(self.file_path)
            print(f"Data loaded successfully. Number of records: {len(self.data)}")
            return self.data
        except Exception as e:
            print(f"Error loading data: {e}")
            return None
    
    def preprocess_data(self):
        if self.data is None:
            self.load_data()
        
        # Handle missing values
        self.data.fillna({
            'Price': 0,
            'Customers': 0,
            'Revenue': 0
        }, inplace=True)
        
        # Ensure date column is in the correct format
        self.data['Date'] = pd.to_datetime(self.data['Date'])
        
        print("Data preprocessing completed successfully.")
        return self.data
```

This base class is responsible for loading data from a CSV file and preprocessing it. It includes a method `load_data()` to load the data and a method `preprocess_data()` to handle missing values and ensure the date column is in the correct format.

### Class `SalonDataAnalyzer`
```python
class SalonDataAnalyzer(DataHandler):
    def total_revenue(self):
        return self.data['Revenue'].sum()
    
    def average_revenue(self):
        daily_revenue = self.data.groupby('Date')['Revenue'].sum()
        return daily_revenue.mean()
    
    def revenue_trend(self):
        return self.data.groupby('Date')['Revenue'].sum().reset_index()
    
    def service_popularity(self):
        return self.data.groupby('Service_Type').agg({
            'Customers': 'sum',
            'Revenue': 'sum'
        }).sort_values(by='Customers', ascending=False).reset_index()
    
    def customer_count(self):
        return self.data['Customers'].sum()
    
    def average_service_price(self):
        return self.data.groupby('Service_Type')['Price'].mean().reset_index()
```

This derived class inherits from `DataHandler` and adds methods for analyzing the data, such as calculating total revenue, average revenue, analyzing revenue trend, analyzing service popularity, calculating total customer count, and calculating average service price.

### Class `SalonVisualizer`
```python
class SalonVisualizer:
    def __init__(self, analyzer):
        self.analyzer = analyzer
    
    def plot_revenue_trend(self):
        trend_data = self.analyzer.revenue_trend()
        
        plt.figure(figsize=(12, 6))
        plt.plot(trend_data['Date'], trend_data['Revenue'], marker='o', linestyle='-')
        plt.title('Daily Revenue Trend')
        plt.xlabel('Date')
        plt.ylabel('Revenue ($)')
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('revenue_trend.png')
        plt.show()
    
    # ... (other visualization methods)
```

This class is responsible for visualizing the data using Matplotlib. It includes methods for visualizing revenue trend, service distribution, customer trend, and service popularity using a pie chart.

### Main Block
```python
if __name__ == "__main__":
    # Create a beauty salon data analyzer object
    analyzer = SalonDataAnalyzer('salon_data_english.csv')
    
    # Load and preprocess data
    analyzer.load_data()
    analyzer.preprocess_data()
    
    # Print basic statistics
    print("\n===== Beauty Salon Statistics =====")
    print(f"Total Revenue: ${analyzer.total_revenue()}")
    print(f"Average Daily Revenue: ${analyzer.average_revenue():.2f}")
    print(f"Total Customer Count: {analyzer.customer_count()} customers")
    
    # Print most popular services
    popular_services = analyzer.service_popularity()
    print("\n===== Most Popular Services =====")
    print(popular_services)
    
    # Create a visualizer object and display charts
    visualizer = SalonVisualizer(analyzer)
    visualizer.plot_revenue_trend()
    visualizer.plot_service_distribution()
    visualizer.plot_customer_trend()
    visualizer.plot_service_popularity_pie()
```

In the main block, we create an instance of `SalonDataAnalyzer`, load and preprocess the data, print basic statistics and most popular services, and create an instance of `SalonVisualizer` to display charts.

## Expected Output

### Basic Statistics
- Total Revenue: Sum of all revenue from all services.
- Average Daily Revenue: Average revenue per day.
- Total Customer Count: Sum of all customers who received services.

### Most Popular Services
A table showing the customer count and revenue for each service type, sorted by customer count in descending order.

### Charts
1. **Daily Revenue Trend**: A line chart showing the evolution of revenue over days.
2. **Revenue Distribution by Service Type**: A bar chart showing total revenue for each service type.
3. **Daily Customer Count Trend**: A line chart showing the evolution of customer count over days.
4. **Customer Distribution by Service Type**: A pie chart showing the percentage of customers for each service type.

## Submission
- Python script (salon_analysis_english.py)
- CSV file (salon_data_english.csv)

## Evaluation Criteria
- **Functionality**: The code should run without errors and produce the expected output.
- **Code Structure**: Proper use of classes and inheritance.
- **Data Handling**: Effective data loading and preprocessing.
- **Visualization**: Clear and informative plots.
- **Documentation**: Code should be well-commented and easy to understand.

## How to Run
1. Ensure that the `salon_data_english.csv` file is in the same directory as the `salon_analysis_english.py` file.
2. Run the code using the following command:
   ```
   python salon_analysis_english.py
   ```
3. Basic statistics will be displayed in the console, and charts will be displayed automatically.
4. Charts will also be saved as image files in the same directory.

## Additional Notes
- The CSV data file can be modified to add more data or edit existing data.
- The code can be modified to add more analyses or visualizations as needed.
- The code can be customized to change the appearance of the charts (e.g., colors, fonts, titles).
