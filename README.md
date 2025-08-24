🦠 COVID-19 Data Tracker
A data visualization and analysis tool that tracks COVID-19 cases, deaths, and vaccination progress across selected countries using real-world data from Our World in Data.

🎯 Project Objectives
• 	Analyze and visualize the progression of COVID-19 cases and deaths over time.
• 	Compare vaccination rollout across countries.
• 	Calculate and interpret death rates to understand severity.
• 	Present global case distribution using an interactive choropleth map.
• 	Generate actionable insights from real-time data.

🛠️ Tools and Libraries Used
    Pandas, matplotlib.pyplot, seaborn, plotly.express

🚀 How to Run/View the Project
1. 	Download the dataset
Ensure you have the latest version of  from Our World in Data.
2. 	Install required libraries
Run the following command in your terminal or notebook:
pip install pandas matplotlib seaborn plotly

3. 	Run the script
Execute the Python script in your preferred IDE or Jupyter Notebook. The script will:
• 	Load and clean the dataset
• 	Filter for selected countries: Nigeria, USA, India, UK, Ghana
• 	Generate line plots for total cases and vaccinations
• 	Calculate death rates
• 	Display an interactive global choropleth map

📈 Key Insights
• 	🇺🇸 USA had the highest total cases by the latest recorded date.
• 	🇳🇬 Nigeria showed a slower vaccination rollout compared to India and USA.
• 	📉 Death rate trends varied significantly across countries, indicating differences in healthcare response and pandemic management.

💡 Reflections
This project demonstrates how data science can be used to monitor public health crises in real time. By combining exploratory data analysis with interactive visualizations, it empowers users to understand the global and regional impact of COVID-19. Future improvements could include:
• 	Adding predictive modeling for future case trends
• 	Incorporating hospitalization and recovery data
• 	Building a web dashboard for public access