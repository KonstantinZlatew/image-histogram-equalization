import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def calculate_histogram(image):
    """
    Изчислява хистограмата на изображение.
    
    Args:
        image: numpy array с интензитети на пикселите (0-255)
    
    Returns:
        histogram: масив с 256 елемента, съдържащ броя пиксели за всеки интензитет
    """
    # Инициализираме хистограма с 256 нива (0-255)
    histogram = np.zeros(256, dtype=int)
    
    # Преброяваме пикселите за всеки интензитет
    for intensity in range(256):
        histogram[intensity] = np.sum(image == intensity)
    
    return histogram

def histogram_equalization(image):
    """
    Изравнява хистограмата на изображение за подобряване на контраста.
    Използва кумулативната функция на разпределение (CDF).
    
    Args:
        image: numpy array с оригиналното изображение
    
    Returns:
        equalized_image: изображение с изравнена хистограма
        transformation: масив с трансформационната функция
    """
    # Получаваме размерите на изображението
    height, width = image.shape
    total_pixels = height * width
    
    # Изчисляваме хистограмата на оригиналното изображение
    histogram = calculate_histogram(image)
    
    # Изчисляваме кумулативната функция на разпределение (CDF)
    cdf = np.zeros(256, dtype=float)
    cdf[0] = histogram[0]
    for i in range(1, 256):
        cdf[i] = cdf[i-1] + histogram[i]
    
    # Нормализираме CDF в диапазона [0, 255]
    # Използваме формулата: new_intensity = (cdf - cdf_min) / (total_pixels - cdf_min) * 255
    cdf_min = cdf[cdf > 0].min()  # Намираме минималната ненулева стойност
    transformation = np.zeros(256, dtype=np.uint8)
    
    for i in range(256):
        if cdf[i] > 0:
            transformation[i] = np.uint8(((cdf[i] - cdf_min) / (total_pixels - cdf_min)) * 255)
    
    # Прилагаме трансформацията към всеки пиксел
    equalized_image = np.zeros_like(image)
    for i in range(height):
        for j in range(width):
            equalized_image[i, j] = transformation[image[i, j]]
    
    return equalized_image, transformation

def process_image(input_path, output_path='result.png'):
    """
    Обработва изображение - чете го, изравнява хистограмата и визуализира резултатите.
    
    Args:
        input_path: път към входното изображение
        output_path: път за запазване на изходното изображение
    """
    # Четем изображението и конвертираме в grayscale
    image = Image.open(input_path)
    
    # Ако изображението е цветно, конвертираме го в сиво
    if image.mode != 'L':
        image = image.convert('L')
    
    # Конвертираме в numpy array
    original_image = np.array(image, dtype=np.uint8)
    
    print("Обработка на изображението...")
    print(f"Размер: {original_image.shape[1]}x{original_image.shape[0]} пиксела")
    
    # Изчисляваме хистограмата на оригиналното изображение
    original_histogram = calculate_histogram(original_image)
    
    # Прилагаме изравняване на хистограмата
    equalized_image, transformation = histogram_equalization(original_image)
    
    # Изчисляваме хистограмата на обработеното изображение
    equalized_histogram = calculate_histogram(equalized_image)
    
    # Създаваме визуализация с 2 реда и 3 колони
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Изравняване на хистограма за подобряване на контраста', fontsize=16, weight='bold')
    
    # Ред 1: Оригинално изображение
    axes[0, 0].imshow(original_image, cmap='gray', vmin=0, vmax=255)
    axes[0, 0].set_title('Оригинално изображение')
    axes[0, 0].axis('off')
    
    # Хистограма на оригиналното изображение
    axes[0, 1].bar(range(256), original_histogram, color='blue', alpha=0.7, width=1)
    axes[0, 1].set_title('Хистограма на оригиналното изображение')
    axes[0, 1].set_xlabel('Интензитет')
    axes[0, 1].set_ylabel('Брой пиксели')
    axes[0, 1].set_xlim([0, 255])
    axes[0, 1].grid(True, alpha=0.3)
    
    # Трансформационна функция
    axes[0, 2].plot(range(256), transformation, color='green', linewidth=2)
    axes[0, 2].set_title('Трансформационна функция')
    axes[0, 2].set_xlabel('Входен интензитет')
    axes[0, 2].set_ylabel('Изходен интензитет')
    axes[0, 2].set_xlim([0, 255])
    axes[0, 2].set_ylim([0, 255])
    axes[0, 2].grid(True, alpha=0.3)
    
    # Ред 2: Обработено изображение
    axes[1, 0].imshow(equalized_image, cmap='gray', vmin=0, vmax=255)
    axes[1, 0].set_title('Изображение след изравняване')
    axes[1, 0].axis('off')
    
    # Хистограма на обработеното изображение
    axes[1, 1].bar(range(256), equalized_histogram, color='red', alpha=0.7, width=1)
    axes[1, 1].set_title('Хистограма след изравняване')
    axes[1, 1].set_xlabel('Интензитет')
    axes[1, 1].set_ylabel('Брой пиксели')
    axes[1, 1].set_xlim([0, 255])
    axes[1, 1].grid(True, alpha=0.3)
    
    # Сравнение на двете хистограми
    axes[1, 2].bar(range(256), original_histogram, color='blue', alpha=0.5, width=1, label='Преди')
    axes[1, 2].bar(range(256), equalized_histogram, color='red', alpha=0.5, width=1, label='След')
    axes[1, 2].set_title('Сравнение на хистограмите')
    axes[1, 2].set_xlabel('Интензитет')
    axes[1, 2].set_ylabel('Брой пиксели')
    axes[1, 2].set_xlim([0, 255])
    axes[1, 2].legend()
    axes[1, 2].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\nРезултатът е запазен в: {output_path}")
    plt.show()
    
    # Запазваме и самото обработено изображение
    equalized_output = output_path.replace('.png', '_equalized_only.png')
    Image.fromarray(equalized_image).save(equalized_output)
    print(f"Обработеното изображение е запазено в: {equalized_output}")
    
    # Показваме статистика
    print("\n=== Статистика ===")
    print(f"Оригинално изображение - min: {original_image.min()}, max: {original_image.max()}, mean: {original_image.mean():.2f}")
    print(f"След изравняване - min: {equalized_image.min()}, max: {equalized_image.max()}, mean: {equalized_image.mean():.2f}")

# Главна програма
if __name__ == "__main__":
    # Въведи името на файла с изображението
    input_filename = input("Въведи името на изображението (напр. image.jpg): ")
    
    try:
        # Обработваме изображението
        process_image(input_filename, output_path='histogram_equalization_result.png')
        print("\n✓ Обработката приключи успешно!")
        
    except FileNotFoundError:
        print(f"\n✗ Грешка: Файлът '{input_filename}' не е намерен!")
        print("Провери дали файлът се намира в същата папка като скрипта.")
    except Exception as e:
        print(f"\n✗ Възникна грешка: {str(e)}")