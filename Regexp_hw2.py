from pprint import pprint
import csv
import re


def find_contact_index_partial(fio_parts, contacts_list):
    """
    Ищет, где начало списка совпадает с fio_parts
    Сравнивает только по фамилии и имени (первые 2 элемента)
    """
    for i, contact in enumerate(contacts_list):
        # Проверяем, что contact достаточно длинный
        if len(contact) >= 2:
            # Сравниваем только фамилию и имя
            if contact[0] == fio_parts[0] and contact[1] == fio_parts[1]:
                return i
    return -1


if __name__ == '__main__':
 # читаем адресную книгу в формате CSV в список contacts_list
 with open("phonebook_raw.csv", encoding="utf-8") as f:
   rows = csv.reader(f, delimiter=",")
   contacts_list = list(rows)
 #регулярное выражение для поиска тлф номеров
 pattern = r"(\+7|8)?\s*(\()?(\d{3})(\))?(\s|\-)*(\d{3})(\s|\-)?(\d{2})(\s|\-)?(\d{2})(\s*)\(*(доб\.)*\s*(\d*)\)*"
 replacement = r"+7(\3)\6-\8-\10\11\12\13" 
 new_contacts_list=[]

 for line in contacts_list:
   fio = " ".join(line[:3]).split()
   # Если нет отчества, добавляем пустую строку
   if len(fio) == 2:
      fio.append('')
   number = re.sub(pattern, replacement, " ".join(line[5:6]))
   contact = fio + line[3:5] + [number] + [line[-1]]
   index = find_contact_index_partial(fio, new_contacts_list)
   if index == -1:
       new_contacts_list.append(contact)
   else:
      for i in range(len(contact)):
          if contact[i] and contact[i].strip():  # если в новом контакте есть непустое значение
             # Если в существующем контакте пусто
             if not new_contacts_list[index][i] or new_contacts_list[index][i].strip() == "":
                new_contacts_list[index][i] = contact[i]
                  
 #код для записи файла в формате CSV
 with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
   datawriter = csv.writer(f, delimiter=',')
   datawriter.writerows(new_contacts_list)