# Netflix Dataset EDA Project

## 📌 Project Overview
This project performs Exploratory Data Analysis (EDA) on the Netflix dataset to understand content distribution, trends over time, genres, and runtime patterns. The project generates visualizations and summary reports for analysis.

---

## 📂 Dataset
Dataset used: Netflix Movies and TV Shows dataset  
File: `netflix1.csv`

Dataset includes:
- Title
- Type (Movie / TV Show)
- Director
- Cast
- Country
- Date Added
- Release Year
- Rating
- Duration
- Genre (listed_in)

---

## ⚙️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

---

## 📊 Analysis Performed
The following analysis was performed:

1. Count of Movies vs TV Shows
2. Content added over time
3. Top 10 genres
4. Runtime distribution
5. Top 10 release years
6. Summary statistics export
7. Visual report generation

---

## 📈 Visualizations Generated
The project generates the following plots:

- Movies vs TV Shows Count
- Content Growth Over Time
- Top 10 Genres
- Runtime Distribution
- Top Release Years

All plots are saved automatically in the report folder.

---

## 📁 Project Structure
Netflix_EDA_Project/
│
├── app.py
├── netflix1.csv
├── requirements.txt
├── README.md
│
└── Netflix_Report_Files/
├── 1_Movies_vs_TVShows.png
├── 2_Content_Over_Time.png
├── 3_Top_Genres.png
├── 4_Runtime_Distribution.png
├── 5_Top_Release_Years.png
├── Netflix_EDA_Summary.csv
└── Project_Report.txt


---

## ▶️ How to Run Project

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
Step 2: Run Application
python app.py
Step 3:

After running, a folder named Netflix_Report_Files will be created containing:

Graph images
Summary CSV
Project report text file
📌 Project Conclusion
Netflix has more Movies than TV Shows.
Content addition increased significantly after 2015.
Drama and International content are among the most common genres.
Most movies have runtime between 80–120 minutes.
Netflix content library has grown rapidly over the years.
👨‍💻 Author

Netflix EDA Internship Project


---

# 📦 Final Tumhare Project Folder me ye 4 files hone chahiye


app.py
netflix1.csv
requirements.txt
README.md