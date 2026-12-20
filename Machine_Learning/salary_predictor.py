"""
Multiple Linear Regression Model for Salary Prediction
Predicts salary based on years of experience, location, and skill set
Uses Gradio for the user interface
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score
import gradio as gr
import joblib

# Generate sample training data
def create_sample_data():
    """Create sample dataset for training the model"""
    np.random.seed(42)
    
    n_samples = 100
    years_experience = np.random.uniform(0, 20, n_samples)
    locations = np.random.choice(['New York', 'San Francisco', 'Chicago', 'Boston', 'Austin'], n_samples)
    skill_levels = np.random.uniform(1, 10, n_samples)  # Skill set rating from 1-10
    
    # Create salary based on features (with some randomness)
    salary = (
        50000 +  # Base salary
        5000 * years_experience +  # Experience bonus
        2000 * (skill_levels ** 1.2) +  # Skill bonus
        np.where(locations == 'San Francisco', 25000, 0) +  # Location bonus
        np.where(locations == 'New York', 20000, 0) +
        np.where(locations == 'Boston', 15000, 0) +
        np.where(locations == 'Austin', 10000, 0) +
        np.random.normal(0, 5000, n_samples)  # Random noise
    )
    
    return pd.DataFrame({
        'years_experience': years_experience,
        'location': locations,
        'skill_level': skill_levels,
        'salary': salary
    })

# Train the model
def train_model():
    """Train the linear regression model"""
    # Create and prepare data
    df = create_sample_data()
    
    # Encode categorical variable (location)
    le = LabelEncoder()
    df['location_encoded'] = le.fit_transform(df['location'])
    
    # Prepare features and target
    X = df[['years_experience', 'location_encoded', 'skill_level']]
    y = df['salary']
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train the model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Evaluate the model
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Model Performance:")
    print(f"R² Score: {r2:.4f}")
    print(f"RMSE: ${rmse:,.2f}")
    print(f"\nModel Coefficients:")
    print(f"Years of Experience: ${model.coef_[0]:,.2f} per year")
    print(f"Location Impact: ${model.coef_[1]:,.2f}")
    print(f"Skill Level: ${model.coef_[2]:,.2f} per point")
    print(f"Intercept (Base Salary): ${model.intercept_:,.2f}")
    
    # Save model and label encoder
    joblib.dump(model, 'salary_model.pkl')
    joblib.dump(le, 'location_encoder.pkl')
    
    return model, le, df

# Load or create model
try:
    model = joblib.load('salary_model.pkl')
    location_encoder = joblib.load('location_encoder.pkl')
    print("Model loaded from disk")
except FileNotFoundError:
    print("Training new model...")
    model, location_encoder, training_data = train_model()

# Define the prediction function for Gradio
def predict_salary(years_experience, location, skill_level):
    """
    Predict salary based on input features
    
    Args:
        years_experience: Years of work experience (0-50)
        location: Work location
        skill_level: Skill level rating (1-10)
    
    Returns:
        Predicted salary and explanation
    """
    try:
        # Validate inputs
        if not (0 <= years_experience <= 50):
            return "Error: Years of experience should be between 0 and 50"
        
        if not (1 <= skill_level <= 10):
            return "Error: Skill level should be between 1 and 10"
        
        # Encode location
        location_encoded = location_encoder.transform([location])[0]
        
        # Make prediction
        features = np.array([[years_experience, location_encoded, skill_level]])
        predicted_salary = model.predict(features)[0]
        
        # Format output
        result = f"""
        📊 Salary Prediction Result:
        
        Input Details:
        • Years of Experience: {years_experience} years
        • Location: {location}
        • Skill Level: {skill_level}/10
        
        💰 Predicted Salary: ${predicted_salary:,.2f}
        """
        
        return result
    
    except Exception as e:
        return f"Error in prediction: {str(e)}"

# Create Gradio interface
def create_interface():
    """Create and launch the Gradio interface"""
    
    with gr.Blocks(title="Salary Predictor", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
        # 💼 Salary Prediction System
        
        Predict your salary based on years of experience, work location, and skill level.
        This model uses multiple linear regression trained on sample data.
        """)
        
        with gr.Row():
            with gr.Column():
                gr.Markdown("### Input Features")
                
                years_exp = gr.Slider(
                    minimum=0,
                    maximum=50,
                    value=5,
                    step=0.5,
                    label="Years of Experience",
                    info="Your total work experience in years"
                )
                
                location = gr.Dropdown(
                    choices=['New York', 'San Francisco', 'Chicago', 'Boston', 'Austin'],
                    value='San Francisco',
                    label="Work Location",
                    info="Choose your work location"
                )
                
                skill_level = gr.Slider(
                    minimum=1,
                    maximum=10,
                    value=5,
                    step=0.5,
                    label="Skill Level",
                    info="Rate your skill level from 1 (beginner) to 10 (expert)"
                )
                
                predict_btn = gr.Button("🔮 Predict Salary", variant="primary", size="lg")
            
            with gr.Column():
                gr.Markdown("### Prediction")
                
                output_text = gr.Textbox(
                    label="Prediction Result",
                    interactive=False,
                    lines=10,
                    placeholder="Click 'Predict Salary' to see the result"
                )
        
        # Connect the prediction function
        predict_btn.click(
            fn=predict_salary,
            inputs=[years_exp, location, skill_level],
            outputs=output_text
        )
        
        # Add example section
        gr.Examples(
            examples=[
                [3, 'San Francisco', 6],
                [10, 'New York', 8],
                [15, 'Boston', 9],
                [2, 'Austin', 4],
                [20, 'Chicago', 10]
            ],
            inputs=[years_exp, location, skill_level],
            outputs=output_text,
            fn=predict_salary,
            cache_examples=False
        )
        
        # Add information section
        gr.Markdown("""
        ### Model Information
        
        **Features Used:**
        - Years of Experience: Increases salary based on work history
        - Location: Different locations have different average salaries
        - Skill Level: Technical proficiency impact on compensation
        
        **Model Type:** Multiple Linear Regression
        
        **Training Data:** 100 sample records with realistic salary patterns
        
        **Disclaimer:** This is a demonstration model. Actual salary predictions depend on many additional factors.
        """)
    
    return demo

if __name__ == "__main__":
    # Create and launch the interface
    interface = create_interface()
    interface.launch(share=True)
