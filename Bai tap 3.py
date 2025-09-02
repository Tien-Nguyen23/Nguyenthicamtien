def ex_01_02():
    lst=list( map(int,input("Nhap so").split()))
    total = 0
    product = 1
    for item in lst:
        total += item
        product *= item
    print(f"Sum of items: {total}")
    print(f"Production of items: {product}")
def ex_03_04():
    lst = list(map(int, input("Nhap so: ").split()))
    largest = lst[0]
    smallest = lst[0]
    for item in lst:
        if item > largest:
            largest=item
        if item < smallest:
            smallest = item
    print(f"Largest number from a list: {largest}")
    print(f"Smallest number from a list: {smallest}")
def ex_05():
    chuoi = ['aba','hsfgfh','1221','python']
    dem = 0
    for st in chuoi:
        if len(st) < 2:
            continue
        if st[0] == st[-1]:
            dem +=1
    print(f"No item with the first and last characters are the same: {dem}")
def ex_06():
    list_ex = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
    def so_cuoi(tup):
        return tup[-1]
    result = sorted(list_ex, key=so_cuoi)
    print(f"Expected Result: {result}")
def ex_07():
    fruits= ['apple', 'banana', 'orange','apple']
    print(list(set(fruits)))
def ex_08():
    list_1= list(map(int, input("Nhap chuoi:").split()))
    def check(lst):
        if not lst:
            print("Danh sach rong")
        else:
            print("Danh sach khong rong")
    print(check(list_1))
def ex_09():
    danh_sach=[1,2,3,4,5]
    danh_sach_copy = danh_sach[:]
    print("Danh sach goc:",danh_sach)
    print("Danh sach sao chep:",danh_sach_copy)
def ex_10():
    words = input("Nhap chuoi:").split()
    def long_words(word_list, n):
        result=[]
        for i in word_list:
            if len(i)>n:
                result.append(i)
        return result
    n = int(input("Nhap so: "))
    print(f"Cac tu co do dai lon hon {n}: {long_words(words,n)}")
def ex_11():
    list_1= input("Nhap chuoi lst1:").split()
    list_2= input("Nhap chuoi lst2:").split()
    def common_member(list_1,list_2):
        for i in list_1:
            if i in list_2:
                return True
            else:
                return False
    print(f"Hai list co tu giong thi tra ket qua {True}: {common_member(list_1,list_2)}")
def ex_12():
    sample_list=['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
    result = [x for i, x in enumerate(sample_list) if i not in (0,4,5)]
    print("Expected Output:", result)
def ex_13():
    mang_3d = []
    for d in range(3):
        layer = []
        for i in range(4):
            row = []
            for c in range(6):
                row.append('*')
            layer.append(row)
        mang_3d.append(layer)
    for layer in mang_3d:
        for row in layer:
            print(row)
        print()
def ex_14():
    numbers = list(map(int,input("Nhap so: ").split()))
    def remove_even(lst):
        result =[]
        for i in lst:
            if i % 2 != 0:
                result.append(i)
        return result
    print("Danh sach sau khi bo so chan:", remove_even(numbers))
def ex_15():
    import random
    my_list = list(map(int,input("Nhap so: ").split()))
    random.shuffle(my_list)
    print("Danh sach sau khi xao tron:",my_list)
def ex_16():
    my_list = [x**2 for x in range(1,31) if x**2 <=30]
    print(" 5 so chinh phuong dau tien và cuoi cung:", my_list[:5],'va', my_list[-5:])
def ex_17():
    def is_prime(n):
        if n<2:
            return False
        for i in range(2, int(n**0.5)+1):
            if n % i ==0:
                return False
        return True

    def all_primes(lst):
        for num in lst:
            if not is_prime(num):
                return False
        return True
    print("data:")
    print("[0, 3, 4, 7, 9]", all_primes([0, 3, 4, 7, 9]))
    print("[3, 5, 7, 13]",all_primes([3, 5, 7, 13]))
    print("[1, 5, 3]",all_primes([1, 5, 3]))
def ex_18():
    import itertools
    my_list = list(map(int,input("Nhap so: ").split()))
    hoan_vi = list(itertools.permutations(my_list))
    print("Tat ca hoan vi của danh sach:",hoan_vi)
    for p in hoan_vi:
        print(p)
def ex_19():
    list_1= list(map(int,input("Nhap so list1: ").split()))
    list_2= list(map(int,input("Nhap so list2: ").split()))
    def lst_deff(list1,list2):
        diff1 = [i for i in list1 if i not in list2]
        diff2 = [i for i in list2 if i not in list1]
        return diff1 + diff2
    print("Khac biet giua hai danh sach:", lst_deff(list_1,list_2))
def ex_20():
    my_list = ['apple', 'banana','orange']
    for index, value in enumerate(my_list):
        print(f"Index: {index}, Value: {value}")
def ex_21():
    my_list = ['x', 'i', 'n', 'c', 'h', 'a', 'o']
    print("Chuoi sau khi chuyen doi:", ''.join(my_list))
def ex_22():
    my_list = ['xin chao', 'python', 'apple']
    print(my_list)
    i = input("Nhap phan tu can tim tu danh sach tren:")
    if i in my_list:
        index = my_list.index(i)
        print(f"Chi so cua '{i}' là:",index)
    else:
        print(f"'{i}' khong co trong danh sach")
def ex_23():
    shallow_list = [[1,2], [3,4],[5,6]]
    def flatten(shallow_lst):
        return [i for lst in shallow_lst for i in lst]
    print("Danh sach ban dau:", shallow_list)
    print("Danh sach sau khi lam phang:",flatten(shallow_list))
def ex_24():
    list1 = [1,2,3]
    list2 = [4,5]
    list2.append(list1)
    print("Danh sach thứ 2 sau khi append:",list2)
def ex_25():
    import random
    my_list = ['python', 'xinchao','apple', 'banana']
    print("Phan tu chon ngau nhien:", random.choice(my_list))
def ex_26():
    list_1 = [10,20,30,40,50]
    list_2 = [30,40,50,10,20]
    list_3 = [10,20,30,60,40]
    def cir_iden(list_1, list_2):
        if len(list_1) != len(list_2):
            return False
        temp = list_1 * 2
        for i in range(len(list_1)):
            if temp[i:i+len(list_2)] == list_2:
                return True
        return False
    print("list_1 và list_2 là circularly identical =>",cir_iden(list_1,list_2))
    print("list_2 và list_3 là circularly identical =>",cir_iden(list_2,list_3))
def ex_27_28():
    numbers = list(map(int, input("Nhap so: ").split()))
    same_number = list(set(numbers))
    if len(same_number)<2:
        print("Danh sach khong du so phan tu")
    else:
        same_number.sort()       #tăng dần lấy số nhỏ thứ 2
        second_smallest= same_number[1]
        same_number.sort(reverse=True) #giảm để lấy số lớn thứ 2
        second_largest = same_number[1]
    print("So nho thu 2 la:",second_smallest)
    print("So lon thu 2 la:",second_largest)
def ex_29():
    my_list = input("Nhap chuoi:").split()
    print("Cac gia tri duy nhat:", list(set(my_list)))
def ex_30():
    my_list= [1,3,3,5,5,5,'python','python']
    lst = {}
    for i in my_list:
        if i in lst:
            lst[i]+=1
        else:
            lst[i]=1
    print("Tan suat cac phan tu:", lst)
def ex_31():
    numbers = list(map(int, input("Nhap so: ").split()))
    low = int(input("Nhap gia tri nho nhat cua khoang:"))
    high = int(input("Nhap gia tri lon nhat cua khoang:"))
    count = 0
    for i in numbers:
        if low <= i <= high:
            count +=1
    print(f"So phan tu trong khoang [{low},{high}] là:",count)
def ex_32():
    my_list = list(map(int, input("Nhập danh sách chính: ").split()))
    sub_list = list(map(int, input("Nhập danh sách con: ").split()))
    def contains_sub(my_list, sub_list):
        n = len(sub_list)
        for i in range(len(my_list) - n + 1):
            if my_list[i:i+n] == sub_list:
                return True
        return False
    if contains_sub(my_list, sub_list):
        print(f"Danh sach {my_list} chua tap con {sub_list}")
    else:
        print(f"Danh sach {my_list} khong chua tap con {sub_list}")
def ex_33():
    my_list = list(map(int, input("Nhập danh sách chính: ").split()))
    def all_sub(lst):
        sub = []
        n = len(lst)
        for i in range(n):
            for j in range(i+1, n+1):
                sub.append(lst[i:j])
        return sub
    print("Tat ca tap con cua {my_list} là:", all_sub(my_list))
def ex_34():
    sample_list = ['p','q']
    n=5
    result = []
    for i in range(1,n+1):
        for item in sample_list:
            result.append(f"{item}{i}")
    print("Ket qua:", result)
def ex_35():
    value = input("Nhap ID hoac chuoi:")
    print(type(value))
    if value.isdigit():
        value = int(value)
    print(type(value))
def ex_36():
    list1 = [1,2,3,5]
    list2 = [2,3,7,8]
    common_list = []
    for i in list1:
        if i in list2:
            common_list.append(i)
    print(list1,list2)
    print("Cac phan tu chung:", common_list)
def ex_37():
    sample_list = [0,1,2,3,4,5]
    for i in range(0, len(sample_list)-1, 2):
        sample_list[i], sample_list[i+1]= sample_list[i+1], sample_list[i]
    print("Ket qua:", sample_list)
def ex_38():
    sample_list = [11,33,50]
    number = ''.join(map(str,sample_list))
    single_num = int(number)
    print("Ket qua:", single_num)
def ex_39():
    my_list = ['hello','hi','apple','app']
    nhom_ki_tu = {}
    for i in my_list:
        first_char = i[0]
        if first_char not in nhom_ki_tu:
            nhom_ki_tu[first_char] = []
        nhom_ki_tu[first_char].append(i)
    print("Ket qua nhom theo ki tu dau:",nhom_ki_tu)
def ex_40():
    num_list = 3
    lists = [[0,1,2] for _ in range(num_list)]
    print(lists)
def ex_41():
    list_1 = ['a','h','f']
    list_2 = ['f','a','g']
    gia_tri_thieu = [x for x in list_1 if x not in list_2]
    gia_tri_thua = [x for x in list_2 if x not in list_1]
    print("Phan tu bi thieu trong danh sach thu 2:", gia_tri_thieu)
    print("Phan tu bi thua trong danh sach thu 2:", gia_tri_thua)
def ex_42():
    my_list = [1,2,3]
    a,b,c = my_list
    print("Bien a:",a)
    print("Bien b:",b)
    print("Bien c:",c)
def ex_43():
    groups = []
    for i in range(1,31,5):
        group = list(range(i,i+5))
        groups.append(group)
    print("Cac nhom 5 so lien tiep:")
    for g in groups:
        print(g)
def ex_44():
    my_list = [(1,3), (2,3),(4,1),(5,2)]
    uni_value = set()
    for i in my_list:
        uni_value.update(i)
    sorted_array = sorted(uni_value)
    print("Mang duy nhat va sap xep:",sorted_array)
def ex_45():
    my_list = [1,2,3,4,6,7,8]
    odd_num = [x for x in my_list if x % 2 !=0]
    print("Cac phan tu le la:",odd_num)
def ex_46():
    my_list = [1,2,3,4]
    ki_tu = 'X'
    new_list = [x for item in my_list for x in (ki_tu,item)]
    print(new_list)
def ex_47():
    my_list = [[1,2,3],['python','hello','ok'],['yes,no']]
    for i in my_list:
        print(i)
def ex_48():
    my_list = [
        {"name": "John","info": {"age":23}},
        {"name": "Mary","info": {"age":30}},
        {"name": "Henry","info": {"age":20}},]
    sorted_list = sorted(my_list, key=lambda x: x["info"]["age"])
    for i in sorted_list:
        print(i)
def ex_49():
    my_list =  ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
    n=3
    def split_every_n(lst,n):
        result = [lst[i::n] for i in range(n)]
        return result
    n=3
    result = split_every_n(my_list,n)
    for i in result:
        print(i)
def ex_50():
    color1 = ["red", "orange", "green", "blue", "white"]
    color2 = ["black", "yellow", "green", "blue"]
    diff1 = list(set(color1) - set(color2))
    diff2 = list(set(color2) - set(color1))
    print("Color1-Color2:",diff1)
    print("Color2-Color1:",diff2)
def ex_51():
    import itertools
    infi_list = itertools.count(1)
    for i,val in enumerate(infi_list):
        if i==10:
            break
        print(val)


if __name__== '__main__':
#ex_01_02()
#ex_03_04()
#ex_05()
#ex_06()
#ex_07()
#ex_08()
#ex_09()
#ex_10()
#ex_11()
#ex_12()
#ex_13()
#ex_14()
#ex_15()
#ex_16()
#ex_17()
#ex_18()
#ex_19()
#ex_20()
#ex_21()
#ex_22()
#ex_23()
#ex_24()
#ex_25()
#ex_26()
#ex_27_28()
#ex_29()
#ex_30()
#ex_31()
#ex_32()
#ex_33()
#ex_34()
#ex_35()
#ex_36()
#ex_37()
#ex_38()
#ex_39()
#ex_40()
#ex_41()
#ex_42()
#ex_43()
#ex_44()
#ex_45()
#ex_46()
#ex_47()
#ex_48()
#ex_49()
#ex_50()
 ex_51()