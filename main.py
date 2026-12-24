import search

base_name = 'messages.sqlite'

'''
print("Введите запрос (чтобы отправить запрос нажмите enter на пустом вводе)")
zapros = []
while True:
    a = input("Ключевое слово: ")
    if a == "":
        break
    if a.strip() != '':
        zapros.append(a.lower().strip())
if zapros != []:
    answer = search.func_search(set(zapros), base_name)
    for word, messes in answer.items():
        print('---------')
        print('Найдено по слову:', word)
        if not messes:
            print("Ничего не найдено")
        else:
            for row in messes:
                print(row)
else:
    print('Ведите корректное ключевое слово')
'''
zapros = input("Введите запрос: ")
if zapros != '':
    print(*search.vectorize_search(zapros, base_name), sep='\n')
else:
    print('Запрос пуст')

