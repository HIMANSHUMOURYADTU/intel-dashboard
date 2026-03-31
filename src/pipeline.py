import pandas as pd
import numpy as np
import scipy.stats as stats
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

def load_and_clean_data(file_path):
    df = pd.read_csv(file_path)
    # Handle missing
    df['quiz_score'] = df['quiz_score'].fillna(-1)
    df['attempts'] = df['attempts'].fillna(0)
    
    # Derived features
    df['avg_time_per_lesson'] = df.groupby('lesson_id')['time_spent'].transform('mean')
    df['engagement_bucket'] = pd.qcut(df['engagement_score'], q=3, labels=['Low', 'Medium', 'High'])
    return df

def funnel_analysis(df):
    funnel = df['stage'].value_counts().reindex(['start', 'lesson_view', 'quiz_attempt', 'completion']).reset_index()
    funnel.columns = ['Stage', 'Count']
    funnel['Conversion Rate'] = funnel['Count'] / funnel['Count'].shift(1, fill_value=funnel['Count'].iloc[0])
    funnel['Drop-off %'] = (1 - funnel['Conversion Rate']) * 100
    return funnel

def ab_testing(df):
    # Perform test using unique users to be statistically sound
    user_lvl_df = df.drop_duplicates(subset=['user_id', 'version', 'completed'])
    group_a = user_lvl_df[user_lvl_df['version'] == 'A']['completed']
    group_b = user_lvl_df[user_lvl_df['version'] == 'B']['completed']
    
    t_stat, p_val = stats.ttest_ind(group_a, group_b)
    
    results = {
        'A_Completion_Rate': group_a.mean(),
        'B_Completion_Rate': group_b.mean(),
        'p_value': p_val,
        'Significant': p_val < 0.05
    }
    return results

def train_predictive_model(df):
    # Use user-level aggregation before modeling
    user_lvl_df = df.sort_values('time_spent', ascending=False).drop_duplicates(subset=['user_id'])
    
    # Prepare data for modeling
    model_df = user_lvl_df.copy()
    model_df = pd.get_dummies(model_df, columns=['device', 'version', 'difficulty_level', 'day_of_week'])
    
    features = [c for c in model_df.columns if c not in ['user_id', 'session_id', 'course_id', 'lesson_id', 'stage', 'drop_off_stage', 'completed', 'engagement_bucket']]
    
    # Target: 1 if dropped off (not completed)
    model_df['target_drop_off'] = 1 - model_df['completed']
    
    X = model_df[features].fillna(-1)
    y = model_df['target_drop_off']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    # Feature importance
    importance = pd.DataFrame({'Feature': features, 'Coefficient': model.coef_[0]})
    importance = importance.sort_values(by='Coefficient', ascending=False)
    
    return model, acc, importance

if __name__ == "__main__":
    df = load_and_clean_data("data/edtech_data.csv")
    print("Funnel Analysis:\n", funnel_analysis(df))
    print("\nA/B Testing Results:\n", ab_testing(df))
    model, acc, importance = train_predictive_model(df)
    print(f"\nModel Accuracy: {acc*100:.2f}%")
    print("\nTop Predictors of Drop-off:\n", importance.head(5))