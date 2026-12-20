# Salary Prediction System with Gradio UI

A multiple linear regression model that predicts salary based on years of experience, work location, and skill level. The model is wrapped in a user-friendly Gradio interface.

## Features

✨ **Model Features:**
- **Multiple Linear Regression** for salary prediction
- Trained on 100 sample records with realistic patterns
- Considers 3 key factors:
  - Years of Experience
  - Work Location (New York, San Francisco, Chicago, Boston, Austin)
  - Skill Level (1-10 scale)

🎨 **User Interface:**
- Interactive Gradio web interface
- Real-time predictions
- Example predictions to get started
- Clear visualization of results
- Input validation and error handling

## Installation

1. **Install required packages:**
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install numpy pandas scikit-learn gradio joblib
```

2. **Python version:** Python 3.7 or higher

## Usage

### Running the Application

```bash
python salary_predictor.py
```

The application will:
1. Load the pre-trained model (or train a new one if not found)
2. Launch the Gradio web interface
3. Display a URL (typically `http://localhost:7860`)
4. Open the interface in your default browser

### Using the Interface

1. **Set Input Parameters:**
   - Use the slider for "Years of Experience" (0-50 years)
   - Select "Work Location" from the dropdown
   - Set "Skill Level" using the slider (1-10 scale)

2. **Make Prediction:**
   - Click the "🔮 Predict Salary" button
   - View the predicted salary immediately

3. **Try Examples:**
   - Click on any of the example rows to auto-fill the form with pre-defined scenarios

## Model Details

### Training Data
The model is trained on 100 synthetic records that follow realistic salary patterns:
- Base salary: $50,000
- Experience multiplier: $5,000 per year
- Location bonuses:
  - San Francisco: +$25,000
  - New York: +$20,000
  - Boston: +$15,000
  - Austin: +$10,000
  - Chicago: Base (no additional bonus)
- Skill level bonus: Varies with expertise
- Random variation for realism

### Model Performance
The model provides:
- **R² Score:** Indicates how well the model explains salary variance
- **RMSE:** Root Mean Square Error showing prediction accuracy in dollars

### Model Coefficients
The trained model outputs:
- Salary impact per year of experience
- Location-based salary adjustment
- Skill level impact on salary
- Base salary intercept

## Files Generated

After first run:
- `salary_model.pkl` - Trained Linear Regression model
- `location_encoder.pkl` - Location label encoder for categorical encoding

## Example Predictions

| Experience | Location | Skill Level | Approx. Salary |
|-----------|----------|------------|-----------------|
| 3 years | San Francisco | 6/10 | $80,000-$85,000 |
| 10 years | New York | 8/10 | $130,000-$140,000 |
| 15 years | Boston | 9/10 | $150,000-$160,000 |
| 2 years | Austin | 4/10 | $55,000-$60,000 |
| 20 years | Chicago | 10/10 | $170,000-$180,000 |

## Code Structure

```python
create_sample_data()      # Generate training dataset
train_model()             # Train the Linear Regression model
predict_salary()          # Make predictions via Gradio
create_interface()        # Build the web UI
```

## Customization

### Modify Training Data
Edit the `create_sample_data()` function to adjust:
- Number of samples
- Experience range
- Locations
- Skill level distribution
- Salary formula

### Customize UI
Edit the `create_interface()` function to:
- Change colors and themes
- Add/remove input fields
- Modify output formatting
- Adjust example data

### Add More Features
To include additional features:
1. Add columns to training data
2. Include them in the model training (`X` features)
3. Add input controls in the Gradio interface
4. Update the `predict_salary()` function

## Troubleshooting

**Model not found error:**
- The model will be retrained automatically on first run
- Ensure write permissions in the working directory

**Port already in use:**
- Gradio will automatically use the next available port
- Or specify a custom port: `interface.launch(server_name="127.0.0.1", server_port=7861)`

**Input validation errors:**
- Ensure years of experience is 0-50
- Skill level must be 1-10
- Location must be from the available options

## Disclaimer

This is a demonstration model using synthetic training data. Actual salary predictions depend on many additional factors including:
- Company size and industry
- Education level
- Certifications
- Negotiation skills
- Market conditions
- Specific job title and role

Use this model for learning and experimentation only, not as a definitive salary reference.

## Requirements

- Python 3.7+
- numpy
- pandas
- scikit-learn
- gradio
- joblib

## License

This project is provided as-is for educational purposes.
