while True :
    number_of_employees = int(input('Enter number of employees : '))

    for number_of_employees in range(1 , number_of_employees + 1):
        print(f'Employee {number_of_employees}')
        employee_name = input('Enter name : ')
        working_days = int(input('Enter number of working_days : '))

        if employee_name == '' or working_days < 0 :
            print('[Cảnh báo] Dữ liệu tên hoặc ngày công không hợp lệ !')
            continue
        else :
            if working_days > 20 :
                evaluate = 'Nhân viên chuyên cần tốt'
            else :
                evaluate = 'Cần cải thiện chuyên cần '
            print(f'''
Thông tin nhân viên 
Name : {employee_name}
Working days : {working_days}
Evaluate : {evaluate}
''')
    choice = input('Continue the program (y / n) : ').lower()
    if choice == 'y':
        continue
    if choice == 'n': 
        print('End program')
    break