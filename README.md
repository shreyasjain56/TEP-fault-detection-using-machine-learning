# Fault Detection and Classification Using Machine Learning – Tennessee Eastman Process (TEP) Dataset

## Project Overview

This project explores the application of Machine Learning techniques for fault detection and classification in chemical processes using the Tennessee Eastman Process (TEP) benchmark dataset.

The objective is to identify different operating conditions and classify process faults using numerical process variables.

The project combines Chemical Engineering knowledge with data analysis and machine learning to investigate how data-driven techniques can support industrial process monitoring.

## Dataset Description

The dataset contains:

- **Total observations:** 2,900
- **Input features:** 52 numerical process variables
- **Target variable:** Condition
- **Operating conditions:** 6 classes

The six classes considered are:

1. Normal
2. Fault-1
3. Fault-3
4. Fault-4
5. Fault-9
6. Fault-15

## Methodology

The project follows these major steps:

1. **Data Loading and Preparation**
   - Load the individual normal and faulty operating-condition datasets.
   - Combine the datasets and assign condition labels.

2. **Exploratory Data Analysis**
   - Examine dataset dimensions and statistical summaries.
   - Check for missing values, duplicate records and infinite values.
   - Analyse feature distributions and correlations.
   - Compare process variables across operating conditions.

3. **Feature Analysis and Selection**
   - Percentage change analysis relative to normal operation.
   - ANOVA-based feature ranking.
   - Variance threshold analysis.
   - Recursive Feature Elimination (RFE).
   - Random Forest feature importance.

4. **Model Development**
   - Logistic Regression
   - Decision Tree
   - Random Forest
   - Support Vector Machine (Linear SVM)

5. **Hyperparameter Tuning**
   - Apply GridSearchCV to optimize the Random Forest classifier.
   - Use cross-validation to evaluate parameter combinations.

6. **Model Evaluation**
   - Accuracy
   - Precision
   - Recall
   - F1-score
   - Confusion Matrix

## Model Performance

### Baseline Model Comparison

| Model | Accuracy |
|---|---:|
| Logistic Regression | 61.90% |
| Decision Tree | 80.17% |
| Random Forest | 87.59% |
| Linear SVM | 62.41% |

### Tuned Random Forest

The tuned Random Forest achieved approximately **88.79% test accuracy** in the reported evaluation.

The final model was evaluated using a classification report and confusion matrix.

*Note: The final tuned model uses all 52 input features. Feature ranking and selection techniques were explored separately as part of the analysis.*

## Visualizations

The project includes visualizations covering:

- Feature distributions across operating conditions.
- Correlation heatmaps.
- Feature importance rankings.
- Model accuracy comparison.
- Final tuned Random Forest confusion matrix.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- VS Code
- Jupyter / Interactive Python environment

## Key Learning Outcomes

- Applying machine learning to chemical process fault classification.
- Understanding multivariable industrial process data.
- Performing exploratory data analysis and feature ranking.
- Comparing classification algorithms.
- Applying hyperparameter tuning and model evaluation.
- Interpreting model performance for industrial process monitoring.

## Future Scope

- Explore anomaly detection techniques.
- Investigate PCA-based process monitoring.
- Study time-series-based fault detection.
- Develop a real-time process monitoring dashboard.
- Explore advanced machine learning and deep learning approaches.

## Project Status

Completed initial machine learning implementation and model evaluation. Further improvements and advanced fault-monitoring techniques can be explored.

## Author

Chemical Engineering Student | Machine Learning and Industrial Process Analytics

**Note:** Dataset attribution and source information should be included here based on the original dataset provider and its usage terms.
