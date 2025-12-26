from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import psycopg2
import json

default_args = {
    'owner': 'lifesync',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'user_data_pipeline',
    default_args=default_args,
    description='Daily user statistics aggregation',
    schedule_interval='0 0 * * *',  # Daily at midnight
    start_date=datetime(2025, 1, 1),
    catchup=False,
)

def fetch_user_workouts():
    """Fetch all user workout data"""
    try:
        conn = psycopg2.connect(
            host="postgres",
            database="lifesync_db",
            user="lifesync",
            password="lifesync"
        )
        cursor = conn.cursor()
        cursor.execute("""
            SELECT user_id, COUNT(*) as workouts, SUM(total_volume) as volume
            FROM workout_sessions
            GROUP BY user_id
        """)
        results = cursor.fetchall()
        cursor.close()
        conn.close()
        return results
    except Exception as e:
        print(f"Error: {e}")
        return []

def calculate_statistics():
    """Calculate user statistics"""
    workouts = fetch_user_workouts()
    stats = []
    for user_id, workout_count, total_volume in workouts:
        stats.append({
            "user_id": user_id,
            "total_workouts": workout_count,
            "total_volume": total_volume or 0,
            "avg_volume": (total_volume or 0) / (workout_count or 1)
        })
    return stats

def save_statistics(ti):
    """Save statistics to database"""
    stats = ti.xcom_pull(task_ids='calculate_statistics')
    
    try:
        conn = psycopg2.connect(
            host="postgres",
            database="lifesync_db",
            user="lifesync",
            password="lifesync"
        )
        cursor = conn.cursor()
        
        for stat in stats:
            cursor.execute("""
                UPDATE user_gamification
                SET updated_at = NOW()
                WHERE user_id = %s
            """, (stat['user_id'],))
        
        conn.commit()
        cursor.close()
        conn.close()
        print(f"Saved {len(stats)} user statistics")
    except Exception as e:
        print(f"Error saving statistics: {e}")

# Tasks
fetch_task = PythonOperator(
    task_id='fetch_workouts',
    python_callable=fetch_user_workouts,
    dag=dag,
)

calculate_task = PythonOperator(
    task_id='calculate_statistics',
    python_callable=calculate_statistics,
    dag=dag,
)

save_task = PythonOperator(
    task_id='save_statistics',
    python_callable=save_statistics,
    dag=dag,
)

# Dependencies
fetch_task >> calculate_task >> save_task
