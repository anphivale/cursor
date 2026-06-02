file_path = 'cursor.txt'
sent_message = "Hey there! This is a secret message!"
with open('cursor.txt', 'w') as file:
    file.write(sent_message)

# 'r+' режим чтения и записи файла
with open('cursor.txt', 'r+') as file:
    original_message = file.read()
    # метод .seek() записывает содержимое только в начало файла
    file.seek(0)
    unsent_message = 'This message has been unsent.'
    # метод .truncate() получает только число. Задает нужную длину нового файла, чтобы не осталась часть предыдущего.
    file.truncate(len(unsent_message))
    file.write(unsent_message)


