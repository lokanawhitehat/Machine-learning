# 💼 Salary Prediction System with Gradio UI

## Project Summary

This project implements a **Multiple Linear Regression model** that predicts salary based on three key factors:
- **Years of Experience** (0-50 years)
- **Work Location** (5 major US cities)
- **Skill Level** (1-10 scale)

The model is wrapped in an interactive **Gradio web interface** for easy use without requiring any coding knowledge.

---

## 📂 Project Files

| File | Purpose |
|------|---------|
| **salary_predictor.py** | 🚀 Main application - Run this to start |
| **test_model.py** | ✅ Test suite to verify model works |
| **requirements.txt** | 📦 Python dependencies |
| **README.md** | 📖 Detailed documentation |
| **QUICKSTART.py** | 🎯 Quick start guide |
| **salary_model.pkl** | 💾 Trained model (auto-generated) |
| **location_encoder.pkl** | 🏷️ Location encoder (auto-generated) |

---

## 🚀 Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python salary_predictor.py
```

### Step 3: Use the Web Interface
- Open your browser to: **http://localhost:7860**
- Adjust the input sliders and dropdowns
- Click **"🔮 Predict Salary"** to get predictions
- Try the example scenarios at the bottom

---

## 📊 Model Details

### Training Data
- **Sample Size:** 100 records
- **Features:** 3 (Experience, Location, Skill Level)
- **Target:** Salary (continuous variable)

### Model Performance
- **R² Score:** 0.9441 (94.41% - Excellent fit!)
- **RMSE:** $9,009.67 (average prediction error)
- **Algorithm:** Multiple Linear Regression (scikit-learn)

### Model Coefficients
```
Base Salary:        $52,820.17
Per Year of Experience: $4,955.73
Skill Level Impact:  $3,801.76 per point
Location Bonus:     $3,155.47 (varies by city)
```

---

## 🎯 Example Predictions

| Experience | Location | Skill | Predicted Salary |
|-----------|----------|-------|-----------------|
| 2 years | Austin | 4/10 | **$77,939** |
| 3 years | San Francisco | 6/10 | **$103,120** |
| 5 years | San Francisco | 7/10 | **$116,833** |
| 10 years | New York | 8/10 | **$142,258** |
| 15 years | Boston | 9/10 | **$164,528** |
| 20 years | Chicago | 10/10 | **$196,263** |

---

## 🛠️ Code Structure

### Main Components

```python
create_sample_data()
├─ Generates 100 training samples
├─ Creates realistic salary patterns
└─ Returns DataFrame with features and targets

train_model()
├─ Splits data (80% train, 20% test)
├─ Trains LinearRegression model
├─ Evaluates performance metrics
├─ Saves model to disk
└─ Returns model and encoders

predict_salary(years, location, skill)
├─ Validates input ranges
├─ Encodes categorical location
├─ Makes prediction
├─ Formats output
└─ Returns formatted result

create_interface()
├─ Builds Gradio UI with:
│  ├─ Input sliders and dropdowns
│  ├─ Prediction button
│  ├─ Output display
│  └─ Example scenarios
└─ Launches web server
```

---

## 📈 How the Model Works

### 1. Data Generation
The system creates realistic training data where salary is calculated as:
```
Salary = Base (50k) 
       + Experience Bonus (5k/year)
       + Skill Bonus (varies with rating)
       + Location Bonus (city-dependent)
       + Random Noise (±5k)
```

### 2. Model Training
- Encodes locations as numbers (Austin=0, Boston=1, etc.)
- Splits data into training (80%) and testing (20%)
- Fits LinearRegression to find optimal coefficients
- Evaluates using R² and RMSE metrics

### 3. Prediction
- Takes user input (experience, location, skill)
- Encodes location using saved encoder
- Applies trained model equation: `y = b₀ + b₁x₁ + b₂x₂ + b₃x₃`
- Returns predicted salary

---

## 🎨 User Interface Features

### Input Controls
- **Years of Experience Slider** (0-50, step 0.5)
- **Location Dropdown** (5 cities)
- **Skill Level Slider** (1-10, step 0.5)
- **Predict Button** (makes prediction)

### Output Display
- Input summary
- Predicted salary (formatted with currency)
- Clear, professional formatting

### Additional Features
- **Example Section:** Pre-filled scenario buttons
- **Documentation:** Model info and disclaimers
- **Error Handling:** Input validation with helpful messages
- **Responsive Design:** Works on desktop and mobile

---

## 🔧 Customization Guide

### Modify Salary Formula
Edit `create_sample_data()`:
```python
salary = (
    40000 +  # Change base salary
    6000 * years_experience +  # Adjust experience multiplier
    # ... modify other factors
)
```

### Add New Locations
1. Update the locations array in `create_sample_data()`
2. Add to dropdown in `create_interface()`
3. Update location bonuses in salary formula
4. Retrain model (delete `.pkl` files)

### Add New Features
1. Add columns to training data
2. Include in model features: `X = df[['col1', 'col2', 'col3', 'col4']]`
3. Add Gradio input control
4. Update `predict_salary()` function
5. Retrain model

### Change UI Theme
```python
# In create_interface():
theme=gr.themes.Soft()  # Try: Default, Glass, Monochrome, etc.
```

---

## 📝 Input Validation

The model validates inputs as follows:
- **Years of Experience:** 0-50 (inclusive)
- **Skill Level:** 1-10 (inclusive)
- **Location:** Must be from predefined list
- Returns error message if validation fails

---

## 💾 Model Persistence

### Auto-Save/Load
- **First Run:** Model is trained and saved to `salary_model.pkl`
- **Subsequent Runs:** Pre-trained model is loaded (much faster)
- **Force Retrain:** Delete `.pkl` files and restart

### File Details
- `salary_model.pkl` - Trained LinearRegression object
- `location_encoder.pkl` - LabelEncoder for locations
- Both files are ~1KB each

---

## 📊 Performance Metrics Explained

### R² Score (0.9441)
- Ranges from 0 to 1
- 0.94 means the model explains 94% of salary variance
- **Interpretation:** Excellent model fit!
- Remaining 6% due to other unmeasured factors

### RMSE ($9,009.67)
- Average prediction error in dollars
- 10% of base salary (reasonable for real-world predictions)
- Useful for understanding confidence intervals
- Actual salary could be ±$9,000 from prediction

---

## 🔍 Testing

### Run Test Suite
```bash
python test_model.py
```

This will:
1. ✅ Train a fresh model
2. ✅ Test predictions on 6 scenarios
3. ✅ Verify model files save/load correctly
4. ✅ Display performance metrics

### Expected Output
```
Model Performance:
R² Score: 0.9441
RMSE: $9,009.67
✅ All tests completed successfully!
```

---

## ⚠️ Important Notes

### This Model Uses Synthetic Data
- **Training data is simulated**, not real
- Follows realistic patterns but not actual market data
- Useful for learning and demonstration
- **Not suitable for real career decisions**

### Actual Salary Depends On
- Company size, industry, type
- Education level, degrees, certifications
- Job title and specific responsibilities
- Geographic cost of living variations
- Negotiation skills and timing
- Market conditions and economy
- Personal factors and preferences

### Best Used For
✅ Learning linear regression concepts  
✅ Understanding Gradio framework  
✅ Demonstrating ML model deployment  
✅ Educational purposes  

---

## 🚨 Troubleshooting

### "Module not found" Error
```bash
pip install -r requirements.txt
```

### "Port 7860 already in use"
Gradio will auto-select the next available port

### Model loading/training issues
```bash
# Delete old model files
rm -f salary_model.pkl location_encoder.pkl
# Restart application - will retrain
python salary_predictor.py
```

### Gradio won't open in browser
Manually open: `http://127.0.0.1:7860`

---

## 📚 Learning Resources

### Concepts Covered
1. **Multiple Linear Regression** - Multi-feature prediction
2. **Categorical Encoding** - Converting text to numbers
3. **Train-Test Split** - Validating model generalization
4. **Model Evaluation** - R² and RMSE metrics
5. **Gradio UI** - Building web interfaces
6. **Model Persistence** - Saving/loading with joblib

### Further Reading
- Scikit-learn Documentation: https://scikit-learn.org/
- Gradio Documentation: https://www.gradio.app/
- Linear Regression Tutorial: https://en.wikipedia.org/wiki/Linear_regression

---

## 📄 License

This project is provided for educational purposes.

---

## 🎓 Summary

This is a **complete, working example** of:
- Building a machine learning model
- Training and evaluating it
- Creating a user-friendly web interface
- Deploying for end-user predictions

Perfect for learning data science concepts!

---

**Happy predicting! 🚀💰**
