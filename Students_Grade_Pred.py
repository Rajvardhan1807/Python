import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
study_hours = np.random.uniform(1, 10, 100)
grades = 50 + 4 * study_hours + np.random.normal(0, 5, 100)
grades = np.clip(grades, 0, 100)  

# Create DataFrame
df = pd.DataFrame({
    'study_hours': study_hours,
    'grade': grades
})

print("Dataset Preview:")
print(df.head(10))
print(f"\nDataset shape: {df.shape}")
print(f"\nStatistics:\n{df.describe()}")

train_size = int(0.8 * len(df))
train_df = df[:train_size]
test_df = df[train_size:]

X_train = train_df['study_hours'].values
y_train = train_df['grade'].values
X_test = test_df['study_hours'].values
y_test = test_df['grade'].values

class LinearRegression:
    def __init__(self):
        self.slope = None
        self.intercept = None
    
    def fit(self, X, y):
        """Train the model using least squares method"""
        n = len(X)
        X_mean = np.mean(X)
        y_mean = np.mean(y)
        
        numerator = np.sum((X - X_mean) * (y - y_mean))
        denominator = np.sum((X - X_mean) ** 2)
        self.slope = numerator / denominator
        self.intercept = y_mean - self.slope * X_mean
    
    def predict(self, X):
        """Make predictions"""
        return self.slope * X + self.intercept
    
    def score(self, X, y):
        """Calculate R-squared score"""
        y_pred = self.predict(X)
        ss_total = np.sum((y - np.mean(y)) ** 2)
        ss_residual = np.sum((y - y_pred) ** 2)
        return 1 - (ss_residual / ss_total)

model = LinearRegression()
model.fit(X_train, y_train)

print(f"\n{'='*50}")
print("Model Training Complete!")
print(f"{'='*50}")
print(f"Learned equation: Grade = {model.intercept:.2f} + {model.slope:.2f} × Study Hours")

y_train_pred = model.predict(X_train)
y_test_pred = model.predict(X_test)

train_r2 = model.score(X_train, y_train)
test_r2 = model.score(X_test, y_test)

train_mae = np.mean(np.abs(y_train - y_train_pred))
test_mae = np.mean(np.abs(y_test - y_test_pred))

print(f"\nTraining R² Score: {train_r2:.4f}")
print(f"Testing R² Score: {test_r2:.4f}")
print(f"Training MAE: {train_mae:.2f}")
print(f"Testing MAE: {test_mae:.2f}")

print(f"\n{'='*50}")
print("Grade Predictions:")
print(f"{'='*50}")
example_hours = [12, 20, 25]
for hours in example_hours:
    predicted_grade = model.predict(np.array([hours]))[0]
    print(f"Study Hours: {hours} → Predicted Grade: {predicted_grade:.2f}")

plt.figure(figsize=(10, 6))
plt.scatter(X_train, y_train, alpha=0.6, label='Training Data', color='blue')
plt.scatter(X_test, y_test, alpha=0.6, label='Testing Data', color='green')

X_line = np.linspace(df['study_hours'].min(), df['study_hours'].max(), 100)
y_line = model.predict(X_line)
plt.plot(X_line, y_line, 'r-', linewidth=2, label='Regression Line')

plt.xlabel('Study Hours', fontsize=12)
plt.ylabel('Grade', fontsize=12)
plt.title('Student Grade Prediction by their Hours (Linear Regression)', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()