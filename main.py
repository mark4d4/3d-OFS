import moviepy as mp
import os

# --- Конфигурация ---
IMAGE_FOLDER = "images"  # Название папки с изображениями
AUDIO_FILE = "media.mp3"  # Название аудиофайла
OUTPUT_VIDEO = "output.mp4"  # Название выходного видеофайла
FPS = 24  # Количество кадров в секунду

# --- Получение списка изображений ---
# Убедимся, что папка с изображениями существует
if not os.path.isdir(IMAGE_FOLDER):
    print(f"Ошибка: Папка '{IMAGE_FOLDER}' не найдена.")
    exit()

# Получаем список всех файлов в папке images
image_files = [os.path.join(IMAGE_FOLDER, f) for f in os.listdir(IMAGE_FOLDER)
               if os.path.isfile(os.path.join(IMAGE_FOLDER, f)) and f.lower().endswith('.png')]

# Сортируем файлы изображений по имени, чтобы они шли в правильном порядке
image_files.sort()

if not image_files:
    print(f"Ошибка: В папке '{IMAGE_FOLDER}' не найдено PNG файлов.")
    exit()

# --- Создание видео из изображений ---
print("Создание видеоряда из изображений...")
video_clip = mp.ImageSequenceClip(image_files, fps=FPS)

# --- Добавление аудио ---
print("Добавление аудиофайла...")
# Проверяем существование аудиофайла
if not os.path.isfile(AUDIO_FILE):
    print(f"Предупреждение: Аудиофайл '{AUDIO_FILE}' не найден. Видео будет создано без звука.")
    audio_clip = None
else:
    audio_clip = mp.AudioFileClip(AUDIO_FILE)

    # Если длительность аудио отличается от длительности видео,
    # мы можем обрезать или зациклить аудио.
    # В данном случае, если аудио короче, оно будет зациклено,
    # а если длиннее - обрезано по длительности видео.
    if audio_clip.duration < video_clip.duration:
        print("Аудио короче видео. Зацикливание аудио...")
        # moviepy автоматически зацикливает, если duration аудио меньше,
        # но можно сделать явно, если нужно больше контроля.
        # audio_clip = audio_clip.loop(duration=video_clip.duration)
        pass # moviepy сама сделает зацикливание в композиции
    elif audio_clip.duration > video_clip.duration:
        print("Аудио длиннее видео. Обрезка аудио...")
        audio_clip = audio_clip.subclip(0, video_clip.duration)

# --- Объединение видео и аудио ---
print(f"Объединение видео и аудио (если есть), запись в '{OUTPUT_VIDEO}'...")
if audio_clip:
    final_clip = video_clip.set_audio(audio_clip)
else:
    final_clip = video_clip

# Запись финального видео
try:
    final_clip.write_videofile(OUTPUT_VIDEO, codec='libx264', audio_codec='aac')
    print(f"Видео '{OUTPUT_VIDEO}' успешно создано!")
except Exception as e:
    print(f"Произошла ошибка при записи видео: {e}")
