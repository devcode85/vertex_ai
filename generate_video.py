import os
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set environment variables from .env file
os.environ["GOOGLE_CLOUD_PROJECT"] = os.getenv("GOOGLE_CLOUD_PROJECT", "")
os.environ["GOOGLE_CLOUD_LOCATION"] = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "True")

from google import genai
from google.genai.types import GenerateVideosConfig

def main():
    # Check if required environment variables are set
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
    if not project_id:
        print("Error: GOOGLE_CLOUD_PROJECT environment variable is not set")
        return
    
    print(f"Using Google Cloud Project: {project_id}")
    
    # Создаем директорию для видео, если её нет
    os.makedirs('output_videos', exist_ok=True)
    
    # Инициализируем клиент
    client = genai.Client()
    
    # Генерируем видео
    print("Генерация видео...")
    operation = client.models.generate_videos(
        model="veo-3.0-generate-preview",
        prompt="small birds chirping in a park, close-up shot, natural lighting, with clear bird sounds",
        config=GenerateVideosConfig(
            aspect_ratio="16:9",
            duration_seconds=8
        ),
    )
    
    print("Ждем завершения операции...")
    while not operation.done:
        time.sleep(15)
        operation = client.operations.get(operation)
        print(f"Статус операции: {operation}")
    
    if operation.error:
        print(f"Ошибка операции: {operation.error}")
        return
        
    if not operation.response or not operation.result.generated_videos:
        print("Ошибка: не удалось получить видео")
        return
    
    # Сохраняем видео
    video_data = operation.result.generated_videos[0].video.video_bytes
    if not video_data:
        print("Ошибка: видео пустое")
        return
    
    # Сохраняем в файл
    with open('output_videos/generated_video.mp4', 'wb') as f:
        f.write(video_data)
    
    print("Готово! Видео сохранено в output_videos/generated_video.mp4")

if __name__ == "__main__":
    main()
