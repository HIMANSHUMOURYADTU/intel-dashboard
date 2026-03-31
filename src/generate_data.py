import pandas as pd
import numpy as np
import random
import os

def generate_synthetic_data(num_users=15000):
    np.random.seed(42)
    random.seed(42)
    
    data = []
    stages = ['start', 'lesson_view', 'quiz_attempt', 'completion']
    
    for user_id in range(1, num_users + 1):
        session_id = f"SESS_{user_id}_{random.randint(1000, 9999)}"
        course_id = f"COURSE_{random.randint(10, 20)}"
        lesson_id = f"LESSON_{random.randint(1, 10)}"
        device = np.random.choice(['desktop', 'mobile', 'tablet'], p=[0.40, 0.50, 0.10])
        day_of_week = random.choice(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
        hour_of_day = int(np.random.normal(14, 4)) % 24
        version = np.random.choice(['A', 'B'], p=[0.5, 0.5])
        difficulty_level = np.random.choice(['easy', 'medium', 'hard'], p=[0.3, 0.5, 0.2])
        
        attempts = 0
        quiz_score = None
        current_stage_idx = 0 # starts at 0
        
        # 1. Transition Start -> Lesson View
        if random.random() > 0.05:
            current_stage_idx = 1
            attempts += 1
            
            # 2. Transition Lesson View -> Quiz Attempt
            prob_to_quiz = 0.85
            if device == 'mobile': prob_to_quiz -= 0.35  # Massive mobile drop-off
            if version == 'B': prob_to_quiz += 0.20      # Gamification saves retention
            if difficulty_level == 'hard': prob_to_quiz -= 0.15
                
            if random.random() < prob_to_quiz:
                current_stage_idx = 2
                
                # Quiz Scoring Logic
                base_score = 75 if difficulty_level == 'easy' else (65 if difficulty_level == 'medium' else 50)
                if version == 'B': base_score += 15 # Hints improve scores dramatically
                
                quiz_score = int(np.clip(np.random.normal(base_score, 12), 0, 100))
                
                # 3. Transition Quiz Attempt -> Completion
                prob_to_complete = 0.85
                if quiz_score < 45: prob_to_complete -= 0.55 # Failing score = rage quit
                if version == 'B': prob_to_complete += 0.15 # Gamified completion milestone
                
                if random.random() < prob_to_complete:
                    current_stage_idx = 3
        
        # Determine status
        completed_status = 1 if current_stage_idx == 3 else 0
        drop_off_stage_val = stages[current_stage_idx] if current_stage_idx < 3 else 'none'
        
        # Generate the event log strictly up to the stage the user reached
        cumulative_time = 0
        for i in range(current_stage_idx + 1):
            stage_name = stages[i]
            
            # Incremental time behavior
            if stage_name == 'start': step_time = random.randint(5, 20)
            elif stage_name == 'lesson_view': step_time = random.randint(45, 200)
            elif stage_name == 'quiz_attempt': step_time = random.randint(60, 300)
            else: step_time = random.randint(10, 40)
            
            cumulative_time += step_time
            
            # Formula for Engagement Score
            eng_score = (cumulative_time / 600) * 40
            if version == 'B': eng_score += 20
            if quiz_score and stage_name in ['quiz_attempt', 'completion']:
                eng_score += (quiz_score / 100) * 40
            eng_score = min(100, round(eng_score, 2))
            
            data.append({
                'user_id': user_id,
                'session_id': session_id,
                'course_id': course_id,
                'lesson_id': lesson_id,
                'stage': stage_name,
                'time_spent': cumulative_time,
                'quiz_score': quiz_score if stage_name in ['quiz_attempt', 'completion'] else None,
                'attempts': attempts if stage_name != 'start' else 0,
                'device': device,
                'day_of_week': day_of_week,
                'hour_of_day': hour_of_day,
                'completed': completed_status,
                'drop_off_stage': drop_off_stage_val,
                'version': version,
                'engagement_score': eng_score,
                'difficulty_level': difficulty_level
            })
            
    df = pd.DataFrame(data)
    
    # Save to data directory
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/edtech_data.csv', index=False)
    print(f"Robust dataset generated successfully! Total events generated: {len(df)}")
    return df

if __name__ == "__main__":
    generate_synthetic_data()