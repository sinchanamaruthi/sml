# 📊 Distribution Drift Detector

A polished Streamlit dashboard for detecting statistical distribution shifts in your data over time.

## 🚀 Quick Start

### Setup (One-time)

**Option 1: Automated Setup (Windows)**
```cmd
setup_venv.bat
```

**Option 2: Manual Setup**
```cmd
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate.bat

# Install dependencies
python -m pip install --upgrade pip
python -m pip install streamlit pandas numpy scipy matplotlib
```

### Run the App

**Option 1: Using the batch file**
```cmd
run_app.bat
```

**Option 2: Manual**
```cmd
# Activate virtual environment
venv\Scripts\activate.bat

# Run the app
streamlit run app.py
```

The app will open at: **http://localhost:8501**

## 📋 Features

- 📤 Upload CSV files
- 🧭 Configure date splits and significance levels
- 📊 Color-coded drift detection results
- 📉 Distribution plots for numeric columns
- 📥 Export drift reports as CSV

## 🧪 Test with Sample Data

The repository includes `sample_data.csv` for testing.

## 📝 Requirements

- Python 3.7+
- Windows (for batch files) or adapt for your OS

## 🔧 Troubleshooting

**If pyarrow fails to install:**
- The setup script uses `--only-binary :all: pyarrow` to avoid cmake requirement
- Streamlit works fine without pyarrow for most use cases

**If virtual environment activation fails:**
- Make sure you're in the project directory
- Try: `python -m venv venv --clear` to recreate

