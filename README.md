# NUMI | Creator Intelligence
[![Live Dashboard](https://img.shields.io/badge/Live_Interactive_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://numi-creator-intelligence.streamlit.app)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-005C84?style=flat)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)

## YouTube Data Analytics & Business Intelligence

An independent, end-to-end data analytics project
examining Akuma Nihmune's YouTube ecosystem through
Python, SQL, API integration and interactive
data visualization.

[View Business Report](BUSINESS_REPORT.md) |
[View SQL Queries](analysis.sql) |
[View Dashboard Code](app.py)

---

## Project Highlights

| KPI | Results |
|---|---:|
| Videos analyzed | 860 |
| Lifetime video views | 70,948,302 |
| Combined reported subscribers | 557,000 |
| Channels analyzed | 2 |
| Duplicate video IDs | 0 |
| Missing values | 0 |
| Highest qualifying engagement | 19.43% |

Data snapshot collected December 24, 2026.

---

## Business Problem

How can a digital content creator identify
high-performing content, improve audience
engagement and make informed publishing decisions?

This project investigates those questions using
publicly available YouTube performance data.

## Technical Architecture

YouTube Data API v3
→ Python
→ Pandas
→ CSV
→ SQLite
→ SQL Analysis

The Streamlit dashboard reads the collected CSV files.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Automated data extraction |
| SQL | Business intelligence queries |
| SQLite | Relational database |
| Pandas | Data preparation and validation |
| Plotly | Interactive visualizations |
| Streamlit | Dashboard development |
| GitHub | Version control and documentation |

## Channel Performance

| Metric | Main Channel | Second Channel |
|---|---:|---:|
| Videos | 205 | 655 |
| Views | 40,445,247 | 30,503,055 |
| Average views | 197,294 | 46,570 |
| Engagement | 4.24% | 6.04% |

## Key Business Insights

- The main channel averaged 4.24 times as
  many lifetime views per video.
- The second channel achieved a 1.80 percentage
  point engagement advantage.
- Music covers represented 60% of the ten
  most-viewed videos.
- The highest individual engagement rate among
  videos with at least 10,000 views was 19.43%.
- The second channel published 29 collected
  videos during June 2026.

## Strategic Recommendations

- Test additional music-related content.
- Experiment with personality-driven storytelling.
- Evaluate cross-channel promotion.
- Monitor publishing frequency.
- Compare video performance at consistent ages.

## Data Quality

- 860 unique video identifiers.
- Zero duplicate video IDs.
- Zero detected missing values.
- Channel-level video counts differ from
  collected records by one per channel.

## Dashboard

Interactive analytics dashboard developed using
Python, Streamlit, Pandas and Plotly.

### Top 15 Videos by Lifetime Views

![Top Performing Videos](top-15-videos-by-lifetime-views.png)

The main channel accounts for 8 of the 10
most-viewed videos. Music covers represent
60% of the top 10.

### Monthly Upload Frequency

![Monthly Upload Counts](monthly-upload-counts.png)

The second channel reached 29 uploads in
June 2026, its highest monthly publishing
volume in the collected dataset.

### Median Lifetime Views by Publication Month

![Median Lifetime Views](median-lifetime-views-by-publication-mon.png)

The main channel demonstrates greater
variation in median lifetime views across
publication months.

Older videos have had more time to accumulate
views, which limits direct comparisons.

---

## Repository Structure

| File | Description |
|---|---|
| collect.py | YouTube API extraction |
| app.py | Interactive dashboard |
| analysis.sql | SQL analysis |
| BUSINESS_REPORT.md | Business findings |
| requirements.txt | Python dependencies |

## Running the Project

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies using
   `pip install -r requirements.txt`.
4. Configure the YOUTUBE_API_KEY environment
   variable with your own restricted API key.
5. Run `python collect.py`.
6. Run `streamlit run app.py`.

## Limitations

Lifetime views are influenced by publication
date and content format. Public YouTube data
does not provide private audience retention,
revenue or click-through metrics.

## About the Analyst

Google Data Analytics Certified

Skills include Python, SQL, data visualization,
API integration and business intelligence.

Professional interests include creator analytics,
social media analytics and digital entertainment.

## Disclaimer

This independent portfolio project is not
officially affiliated with Akuma Nihmune.
