import os

folder = 'files'
files = ['1.txt', '2.txt', '3.txt']
output_file = 'result.txt'

file_data = []

for filename in files:
    filepath = os.path.join(folder, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        file_data.append({
            'name': filename,
            'line_count': len(lines),
            'content': lines
        })

# Сортировка по количеству строк
file_data.sort(key=lambda x: x['line_count'])

# Запись в итоговый файл
with open(output_file, 'w', encoding='utf-8') as f:
    for item in file_data:
        f.write(item['name'] + '\n')           # Имя файла
        f.write(str(item['line_count']) + '\n') # Количество строк
        f.writelines(item['content'])           # Содержимое
        f.write('\n')  # Пустая строка между блоками (для разделения)