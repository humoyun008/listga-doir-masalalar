1
raqamlar = [3, 7, 2, 9, 5]
soni = len(raqamlar)
print("Listdagi elementlar soni:", soni)
2
sonlar = []
for i in range(5):
    son = float(input(f"{i+1}-sonni kiriting: "))
    sonlar.append(son)
eng_kichik = min(sonlar)
print("Kiritilgan sonlar:", sonlar)
print("Eng kichik son:", eng_kichik)
3
sonlar = [3, 8, 12, 5, 7, 10, 4]
juftlar = [x for x in sonlar if x % 2 == 0]
print("Juft sonlar:", juftlar)
4
sonlar = [4, -2, 7, -5, 0, -1, 9]
manfiy_soni = len([x for x in sonlar if x < 0])
print("Manfiy sonlar soni:", manfiy_soni)
5
sonlar = [2, 5, 7, 10, 3]
yigindi = sum(sonlar)
print("Elementlar yig'indisi:", yigindi)
6
sonlar = [9, 2, 14, 7, 5]
print("Eng katta son:", max(sonlar))
print("Eng kichik son:", min(sonlar))
7
sonlar = []

for i in range(10):
    son = float(input(f"{i+1}-sonni kiriting: "))
    sonlar.append(son)

musbatlar = [x for x in sonlar if x > 0]
print("Musbat sonlar:", musbatlar)
8
sonlar = [3, 9, 10, 15, 7, 18, 21]
uchga_karrali = [x for x in sonlar if x % 3 == 0]
print("3 ga karrali sonlar:", uchga_karrali)
9
ism = input("Ismingizni kiriting: ")

if ism == "Ali":
    print("Salom, Ali!")
else:
    print("Salom, mehmon!")
10
sonlar = [12, 3, 7, -2, 10, 5, 0, 9]
natija = [x for x in sonlar if 0 < x < 10]
print("0 dan katta va 10 dan kichik sonlar:", natija)
11
sonlar = [2, 5, 8, 10, 15, 20]
kiritilgan = int(input("Son kiriting: "))

if kiritilgan in sonlar:
    print(f"{kiritilgan} listda bor.")
else:
    print(f"{kiritilgan} listda yo'q.")
12
sonlar = [25, 40, 30, 10, 5]
yigindi = sum(sonlar)

if yigindi > 100:
    print("Katta")
else:
    print("Kichik")
13
sonlar = [3, 8, 10, 5, 12]
juft_yigindi = sum([x for x in sonlar if x % 2 == 0])
print("Juft sonlar yig'indisi:", juft_yigindi)
14
sonlar = [4, 0, 9, 7, 3]

if 0 in sonlar:
    print("Listda 0 bor.")
else:
    print("Listda 0 yo'q.")
15
sonlar = [10, 25, 7, 40, 15]
eng_katta = max(sonlar)
indeks = sonlar.index(eng_katta)

print("Eng katta son:", eng_katta)
print("Eng katta sonning indeksi:", indeks)
16
yosh = int(input("Yoshingizni kiriting: "))

if yosh < 7:
    print("Bog'cha")
elif yosh < 18:
    print("Maktab")
elif yosh < 25:
    print("Talaba")
else:
    print("Ishchi")
17
lst = [12, 45, 23, 67, 89, 34, 90, 11]
print(sorted(lst)[-3:])
18
lst = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print(lst[1::2])
19
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))
if a > b:
    print("Birinchi son katta")
elif a < b:
    print("Ikkinchi son katta")
else:
    print("Ikkalasi teng")
20
lst = [1, 2, 3, 4, 5]
print(lst == sorted(lst))
21
lst = [1, 2, 3, 4, 5]
print(lst == sorted(lst))
22
names = ["Ali", "Vali", "Gul", "Dilshod", "Sardor", "Nodir", "Malika", "Olim", "Aziza", "Anvar"]
ism = input("Ismingizni kiriting: ")
print("Bor" if ism in names else "Yo'q")
23
numbers = [1, 2, 3, 4, 5, 6]
result = ["Even" if n % 2 == 0 else "Odd" for n in numbers]
print(result)
24
numbers = [3, 12, 9, 25, 10]
result = ["Katta" if n > 10 else "Kichik" for n in numbers]
print(result)
25
numbers = [-3, 4, 8, -2, 11, 14]
sum_even_positive = sum(n for n in numbers if n > 0 and n % 2 == 0)
print(sum_even_positive)
26
words = ["salom", "kitob", "python"]
reversed_words = [w[::-1] for w in words]
print(reversed_words)
27
numbers = [int(input(f"{i+1}-son: ")) for i in range(10)]
even_numbers = [n for n in numbers if n % 2 == 0]
if even_numbers:
    print("Eng kichik juft son:", min(even_numbers))
else:
    print("Juft son yo'q")
28
numbers = [2, 5, 7, 8, 10, 3, 9, 4, 12, 15]
toq = sum(1 for n in numbers if n % 2 == 1)
juft = sum(1 for n in numbers if n % 2 == 0)
print("Toq sonlar:", toq, "| Juft sonlar:", juft)
29
lst = [1, 2, 3, 4, 5, 1]
print("Yagona elementlarmi:", len(lst) == len(set(lst)))
30
soz = input("So'z kiriting: ")
lst = []
if len(soz) > 5:
    lst.append(soz)
print(lst)
31
numbers = [3, -5, 0, 8, -2, 9, 0, 7, 12, -4]
filtered = [n for n in numbers if n > 0]
print(filtered)
32
balls = [int(input(f"{i+1}-ball: ")) for i in range(3)]
if sum(balls)/3 > 60:
    print("O'tgan")
else:
    print("Yiqilgan")
33
a = [1, 2, 3]
b = [3, 2, 1]
print("Bir xil elementlarmi:", set(a) == set(b))
34
lst = [4, 0, 3, 0, 2, 1]
sorted_lst = sorted([x for x in lst if x != 0]) + [0]*lst.count(0)
print(sorted_lst)
35
lst = [1, 2, 2, 2, 3, 4]
found = any(lst[i] == lst[i+1] == lst[i+2] for i in range(len(lst)-2))
print("Ketma-ket 3 ta bir xil son bormi:", found)
36
numbers = [int(input(f"{i+1}-son: ")) for i in range(10)]
print("Tartiblangan" if numbers == sorted(numbers) else "Tartibsiz")
37
son = int(input("Son kiriting: "))

if son % 3 == 0 and son % 5 == 0:
    print("FizzBuzz")
else:
    print("FizzBuzz emas")
37
sonlar = [12, -4, 7, 0, -9, 5, 3, -2, 10, -6, 5, -4]

takrorlar = list(set([x for x in sonlar if sonlar.count(x) > 1]))
print("Takrorlanuvchilar:", takrorlar if takrorlar else "Yo'q")
38
sonlar = [12, -4, 7, 0, -9, 5, 3, -2, 10, -6]

ortacha = sum(sonlar) / len(sonlar)
katta_ortacha = [x for x in sonlar if x > ortacha]
print("O'rtacha qiymat:", ortacha)
print("O'rtachadan katta elementlar:", katta_ortacha)
39
sonlar = [12, -4, 7, 0, -9, 5, 3, -2, 10, -6]
manfiylar = [x for x in sonlar if x < 0]
print("Manfiylar: ", manfiylar)
40
sonlar = [12, -4, 7, 0, -9, 5, 3, -2, 10, -6]
yangi_list = [x - 2 if x > 5 else x for x in sonlar]
print("5 dan katta bo'lganlar 2 ga kamaytirilgan: ", yangi_list)