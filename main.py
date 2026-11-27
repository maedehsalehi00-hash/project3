
from Student import *

def main():
    # دریافت نام کاربر
    name = input("Enter Student name: ")
    
    # دریافت لیست نمرات (با فاصله از هم جدا شوند)
    grades_input = input("Enter grades (separated by space): ")
    grades_list = [float(x) for x in grades_input.split()]
    
    # فراخوانی توابع
    avg = Avg(grades_list)
    max_val = max_grade(grades_list)
    min_val = min_grade(grades_list) # نمره min هم محاسبه شد
    status = check_status(avg)
    
    # نمایش خروجی دقیقاً مشابه وایت‌برد
    print("-" * 20)
    print(f"student: {name}")
    print(f"Avg = {avg}")
    print(f"max = {max_val}")
    print(f"status = {status}")

if name == "main":
    main()