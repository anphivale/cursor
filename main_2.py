import csv

max_sales = 0
best_row = None

with open("Bestseller - Sheet1.csv", "r", encoding="utf-8") as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        # Пропустите строку заголовка
        if row[0] == "book_title":  # Измените индекс, если заголовок отличается
            continue
        try:
            sales = float(row[4])  # Assuming 'sales in millions' is at index 4
        except ValueError:
            continue  # Пропустить строки с неверными данными о продажах
        if sales > max_sales:
            max_sales = sales
            best_row = row

# Проверить если мы нашли бестселлер
if best_row:
    print("Best seller:", best_row)

    # Записать бестселлер в новый файл
    with open("bestseller_info.csv", "w", newline='', encoding='utf-8') as outfile:
        csv_writer = csv.writer(outfile)
        # Предположим, что первая строка исходного файла — это заголовок
        with open("Bestseller - Sheet1.csv", "r", encoding='utf-8') as file:
            header = next(csv.reader(file))
        csv_writer.writerow(header)
        # Записать колонку с бестселлером
        csv_writer.writerow(best_row)
else:
    print("No data found or sales data invalid.")

















