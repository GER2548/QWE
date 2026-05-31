import os
import shutil

print("=== ПОМОЩНИК ДЛЯ СПОРТИВНОГО ПРОГРАММИРОВАНИЯ ===")
print("1. Создать новую папку контеста")
print("2. Удалить старую папку контеста")
print("================================================")

choice = input("Выбери действие (напиши 1 или 2): ")

if choice == "1":
    contest_name = input("Введи название контеста (без пробелов): ")
    
    if not os.path.exists(contest_name):
        os.mkdir(contest_name)
        
        cpp_template = """#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);
    
    return 0;
}
"""
        file_path = f"{contest_name}/A.cpp"
        with open(file_path, "w") as file:
            file.write(cpp_template)
            
        print(f"Успех! Папка '{contest_name}' создана с файлом A.cpp.")
    else:
        print(f"Ошибка: Папка с именем '{contest_name}' уже существует!")

elif choice == "2":
    folder_to_delete = input("Введи название папки для удаления: ")
    
    if os.path.exists(folder_to_delete):
        shutil.rmtree(folder_to_delete)
        print(f"Готово! Папка '{folder_to_delete}' успешно удалена.")
    else:
        print(f"Ошибка: Папка '{folder_to_delete}' не найдена!")

else:
    print("Неверный ввод. Пожалуйста, запусти программу заново и выбери 1 или 2.")