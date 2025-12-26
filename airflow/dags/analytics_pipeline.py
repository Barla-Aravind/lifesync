from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
import psycopg2

default_args = {
    'owner': 'lifesync',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'analytics_pipeline',
    default_args=default_args,
    description='Hourly analytics processing',
    schedule_interval='0 * * * *',  # Every hour
    start_date=datetime(2025, 1, 1),
    catchup=False,
)

def process_analytics():
    """Process analytics data"""
    try:
        conn = psycopg2.connect(
            host="postgres",
            database="lifesync_db",
            user="lifesync",
            password="lifesync"
        )
        cursor = conn.cursor()
        
        # Get workout trends
        cursor.execute("""
            SELECT 
                DATE(session_date) as workout_date,
                COUNT(*) as daily_workouts,
                AVG(total_volume) as avg_volume
            FROM workout_sessions
            WHERE session_date > NOW() - INTERVAL '7 days'
            GROUP BY DATE(session_date)
            ORDER BY workout_date DESC
        """)
        
        workout_trends = cursor.fetchall()
        
        # Get nutrition trends
        cursor.execute("""
            SELECT 
                DATE(meal_date) as meal_date,
                COUNT(*) as daily_meals,
                SUM(protein_grams) as total_protein,
                SUM(carbs_grams) as total_carbs,
                SUM(fats_grams) as total_fats
            FROM meal_logs
            WHERE meal_date > NOW() - INTERVAL '7 days'
            GROUP BY DATE(meal_date)
            ORDER BY meal_date DESC
        """)
        
        nutrition_trends = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        print(f"Analytics processed: {len(workout_trends)} workout days, {len(nutrition_trends)} nutrition days")
        return {"status": "success"}
    except Exception as e:
        print(f"Error processing analytics: {e}")
        return {"status": "error"}

# Tasks
process_task = PythonOperator(
    task_id='process_analytics',
    python_callable=process_analytics,
    dag=dag,
)
