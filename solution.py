import csv
import re
from pprint import pprint

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

print("Исходные данные")
pprint(contacts_list)

header = contacts_list[0]
contacts = contacts_list[1:]

def fix_name(contact):
    full_name_parts = " ".join(contact[:3]).split()
    lastname  = full_name_parts[0] if len(full_name_parts) > 0 else ""
    firstname = full_name_parts[1] if len(full_name_parts) > 1 else ""
    surname   = full_name_parts[2] if len(full_name_parts) > 2 else ""
    return [lastname, firstname, surname] + contact[3:]

contacts = [fix_name(c) for c in contacts]

print("\nПосле исправления имен")
pprint(contacts)

def fix_phone(phone):
    if not phone:
        return phone
    ext_match = re.search(r'(?:доб\.?|ext\.?|#)\s*(\d+)', phone, re.IGNORECASE)
    ext = f" доб.{ext_match.group(1)}" if ext_match else ""
    digits = re.sub(r'\D', '', phone)
    if digits.startswith(('8', '7')):
        digits = digits[1:]
    match = re.fullmatch(r'(\d{3})(\d{3})(\d{2})(\d{2})', digits)
    if match:
        formatted = f"+7({match.group(1)}){match.group(2)}-{match.group(3)}-{match.group(4)}{ext}"
        return formatted
    return phone


def fix_phones_in_contacts(contacts):
    result = []
    for contact in contacts:
        fixed = contact.copy()
        fixed[5] = fix_phone(contact[5])
        result.append(fixed)
    return result

contacts = fix_phones_in_contacts(contacts)

print("\nПосле исправления телефонов")
pprint(contacts)

def merge_contacts(contacts):
    merged = {}
    for contact in contacts:
        key = (contact[0], contact[1])
        if key not in merged:
            merged[key] = contact.copy()
        else:
            existing = merged[key]
            for i in range(len(existing)):
                if not existing[i] and contact[i]:
                    existing[i] = contact[i]
    return list(merged.values())

contacts = merge_contacts(contacts)

print("\nПосле объединения дублей")
pprint(contacts)

final_contacts = [header] + contacts

with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(final_contacts)