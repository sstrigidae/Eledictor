# Election Outcome Prediction Using Socio-Economic and Demographic Data

> “Democracy is the worst form of Government except for all those other forms that have been tried from time to time.”  
> — *Winston Churchill*

## 📘 Overview
This project explores whether **historical election data**, combined with **demographic** and **socio-economic indicators**, can be used to **predict election outcomes**.  
Rather than delivering absolute forecasts, the goal is to **identify correlations, dependencies, and interpretable patterns** that can help explain voting behavior and inform future research.

## 🎯 Objectives
1. **Data Collection & Preprocessing:**  
   Gather and clean election, demographic, and economic data from multiple public datasets.  
2. **Exploratory Analysis:**  
   Identify relationships between socio-economic indicators and election outcomes.  
3. **Model Development:**  
   Train predictive models to estimate outcomes (e.g., ideological orientation of winning parties).  
4. **Evaluation & Interpretation:**  
   Assess model accuracy and highlight key influencing factors.  
5. **Insight Delivery:**  
   Build a transparent, data-driven framework for understanding global electoral trends.

## 📊 Data Strategy
Due to limited data availability for some regions, the project primarily uses **Europe & USA** as a baseline and complements it with additional datasets from other continents when available.

### **Main Sources**
- [Comparative Political Data Set (CPDS)](https://cpds-data.org/data/)
- [National Elections Database](https://www.nationalelectionsdatabase.com)
- [UNdata](https://data.un.org/Data.aspx?d=POP&f=tableCode%3A22)
- [World Bank GDP per capita](https://data.worldbank.org/indicator/NY.GDP.PCAP.CD)
- [IMF Government Debt (% of GDP)](https://www.imf.org/external/datamapper/GG_DEBT_GDP@GDD/SWE)
- [Income Inequality (Gini Coefficient)](https://ourworldindata.org/grapher/economic-inequality-gini-index)
- [World Bank Gini Index](https://data.worldbank.org/indicator/SI.POV.GINI)
- [World Bank Unemployment Rate](https://data.worldbank.org/indicator/SL.UEM.TOTL.NE.ZS)
- [Trading Economics Unemployment Data (2024–2025)](https://tradingeconomics.com/country-list/unemployment-rate?continent=world)
- [World Bank Literacy Rate](https://data.worldbank.org/indicator/SE.ADT.LITR.ZS)

### **Data Integration**
- Harmonized using **ISO country codes**  
- Aligned by year and region  
- Missing values filled using **regional means**  
- Outliers and duplicates handled via preprocessing scripts  

## 🧮 Prediction Task
Regression problem predicting **ideological position of the winning party** on a `[-1, 1]` scale.  

### Sources for Ideology:
- [Manifesto Project (MARPOR)](https://manifesto-project.wzb.eu/)
- [ParlGov](https://www.parlgov.org/)
- [CPDS](https://cpds-data.org/data/)

## ⚖️ Ethical & Legal Considerations
- Public, aggregated data only  
- Respect for website terms during scraping  
- No privacy risks (GDPR-compliant)  
- Biases identified and documented  

## 🧠 Research Question
> Can we use historical election data and socio-economic indicators to predict election outcomes?

## 🛠️ Technologies
Python, pandas, scikit-learn, matplotlib, seaborn, Jupyter Notebook

## 📁 Repository Structure
data/, notebooks/, scripts/, models/, results/, README.md

## 🧾 License
Open License — Attribution Required (similar to CC BY 4.0 / MIT with attribution clause)  
