#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Beauty Salon Data Analysis Project
This project aims to analyze beauty salon data using Python libraries: NumPy, Pandas, and Matplotlib.
It implements an object-oriented approach using inheritance to create a structured codebase
that performs data loading, analysis, and visualization.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


class DataHandler:
    """
    Base class for handling data loading and preprocessing.
    
    Attributes:
        file_path (str): Path to the CSV data file.
        data (DataFrame): DataFrame containing the loaded data.
    """
    
    def __init__(self, file_path):
        """
        Initialize a DataHandler object.
        
        Args:
            file_path (str): Path to the CSV data file.
        """
        self.file_path = file_path
        self.data = None
    
    def load_data(self):
        """
        Load data from a CSV file into a DataFrame.
        
        Returns:
            DataFrame: The loaded DataFrame.
        """
        try:
            self.data = pd.read_csv(self.file_path)
            print(f"Data loaded successfully. Number of records: {len(self.data)}")
            return self.data
        except Exception as e:
            print(f"Error loading data: {e}")
            return None
    
    def preprocess_data(self):
        """
        Process missing data and clean it.
        
        Returns:
            DataFrame: The processed DataFrame.
        """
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


class SalonDataAnalyzer(DataHandler):
    """
    Derived class for analyzing beauty salon data.
    
    Inherits from:
        DataHandler: The base class for handling data.
    """
    
    def total_revenue(self):
        """
        Calculate the total revenue.
        
        Returns:
            float: The total revenue.
        """
        return self.data['Revenue'].sum()
    
    def average_revenue(self):
        """
        Calculate the average daily revenue.
        
        Returns:
            float: The average daily revenue.
        """
        daily_revenue = self.data.groupby('Date')['Revenue'].sum()
        return daily_revenue.mean()
    
    def revenue_trend(self):
        """
        Analyze revenue trend by date.
        
        Returns:
            DataFrame: DataFrame showing total revenue grouped by date.
        """
        return self.data.groupby('Date')['Revenue'].sum().reset_index()
    
    def service_popularity(self):
        """
        Analyze the popularity of different services.
        
        Returns:
            DataFrame: DataFrame showing customer count and revenue for each service type.
        """
        return self.data.groupby('Service_Type').agg({
            'Customers': 'sum',
            'Revenue': 'sum'
        }).sort_values(by='Customers', ascending=False).reset_index()
    
    def customer_count(self):
        """
        Calculate the total customer count.
        
        Returns:
            int: The total customer count.
        """
        return self.data['Customers'].sum()
    
    def average_service_price(self):
        """
        Calculate the average price of each service.
        
        Returns:
            DataFrame: DataFrame showing the average price of each service type.
        """
        return self.data.groupby('Service_Type')['Price'].mean().reset_index()


class SalonVisualizer:
    """
    Class for visualizing beauty salon data.
    
    Attributes:
        analyzer (SalonDataAnalyzer): A beauty salon data analyzer object.
    """
    
    def __init__(self, analyzer):
        """
        Initialize a SalonVisualizer object.
        
        Args:
            analyzer (SalonDataAnalyzer): A beauty salon data analyzer object.
        """
        self.analyzer = analyzer
    
    def plot_revenue_trend(self):
        """
        Visualize revenue trend.
        """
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
    
    def plot_service_distribution(self):
        """
        Visualize service distribution.
        """
        service_data = self.analyzer.service_popularity()
        
        plt.figure(figsize=(10, 6))
        bars = plt.bar(service_data['Service_Type'], service_data['Revenue'])
        plt.title('Revenue Distribution by Service Type')
        plt.xlabel('Service Type')
        plt.ylabel('Revenue ($)')
        plt.xticks(rotation=45)
        
        # Add revenue values above each bar
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 50,
                    f'{int(height)}',
                    ha='center', va='bottom', rotation=0)
        
        plt.tight_layout()
        plt.savefig('service_distribution.png')
        plt.show()
    
    def plot_customer_trend(self):
        """
        Visualize customer trend.
        """
        customer_data = self.analyzer.data.groupby('Date')['Customers'].sum().reset_index()
        
        plt.figure(figsize=(12, 6))
        plt.plot(customer_data['Date'], customer_data['Customers'], marker='o', linestyle='-', color='green')
        plt.title('Daily Customer Count Trend')
        plt.xlabel('Date')
        plt.ylabel('Number of Customers')
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('customer_trend.png')
        plt.show()
    
    def plot_service_popularity_pie(self):
        """
        Visualize service popularity using a pie chart.
        """
        service_data = self.analyzer.service_popularity()
        
        plt.figure(figsize=(10, 8))
        plt.pie(service_data['Customers'], labels=service_data['Service_Type'], autopct='%1.1f%%',
                shadow=True, startangle=90)
        plt.title('Customer Distribution by Service Type')
        plt.axis('equal')  # Make the chart circular
        plt.tight_layout()
        plt.savefig('service_popularity_pie.png')
        plt.show()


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
