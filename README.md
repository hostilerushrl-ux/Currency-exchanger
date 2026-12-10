# Currency Converter & Trend Analyzer

A lightweight, interactive web application built entirely in **Python** with **Streamlit** to convert major currencies (USD, EUR, JPY, VND, etc.) and analyze short-term exchange rate trends.

 **Supported App UI Languages:** English | Tiếng Việt | 日本語  
 **Web:(https://currnex.netlify.app)**`

![App Screenshot](assets/demo.png)

## About This Project & Development Workflow
I am an AI student focusing primarily on **Python and data processing** rather than frontend web development (HTML/CSS/JS). 

To build a complete, functional web application without getting bogged down in frontend boilerplate, I adopted a human-in-the-loop AI workflow:
- **My Role (Architecture & Data Logic):** Designed the modular project structure (`app.py` vs. `data_service.py`), implemented API fetching with caching, handled non-trading weekend gaps in time-series data, and built the statistical trend analysis using `pandas` and `numpy`.
- **AI Assistance:** Assisted in scaffolding the Streamlit UI components, structuring the multi-language translation dictionary, and refining edge-case error handling.

## Key Features
- **Automated Daily Rates:** Fetches daily reference exchange rates from the [Frankfurter REST API](https://frankfurter.dev) with 1-hour caching (`@st.cache_data`) to prevent redundant requests.
- **10 Major Currencies:** Instant conversion across USD, EUR, JPY, VND, GBP, KRW, SGD, AUD, CAD, and CNY.
- **Statistical Trend & Volatility:** Calculates session-over-session percentage change, standard deviation (volatility), and a linear regression baseline (`numpy.polyfit`) to estimate next-session direction.
- **Multilingual Interface:** Built-in switcher supporting **English**, **Vietnamese**, and **Japanese**.

## Project Structure
```text
currency-changer/
├── app.py              # Streamlit UI and localization dictionary
├── data_service.py     # API client, caching, and pandas/numpy analytics
├── requirement.txt    # Python dependencies
├── .gitignore          # Ignored local environments and cache files
└── README.md           # Project documentation
```

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com<username>/currency-converter-ai.git
   cd currency-converter-ai
   ```

2. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Run the Streamlit app:**
   ```bash
   python -m streamlit run app.py
   ```

## Lessons Learned & Technical Notes
- **Handling Market Closures:** Foreign exchange reference rates are not published on weekends. The data fetcher queries a wider date buffer (`1.5x` the requested window) before slicing the exact number of trading sessions.
- **Disclaimer:** The next-session projection uses simple linear regression over the selected window for analytical demonstration purposes only and should not be treated as financial advice.
