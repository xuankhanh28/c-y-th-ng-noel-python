import time 
import random

ten_cay1 = input("Nhập tên cây: ").upper()
ten_cay =ten_cay1.replace(" " ,"").strip()
do_dai = len(ten_cay)

#đọ cao thân cây
if do_dai <8 :
    so_dong_than_cay = 2
elif do_dai >= 10 :
    so_dong_than_cay = 4
elif do_dai >= 20 :
    so_dong_than_cay = 6


lst_cay = []

#lá cây
for i in range(0,do_dai):
    le_trai = ' ' *(do_dai - i)
    if i == 0:
        dong1 =le_trai + ten_cay[0]
        lst_cay.append(dong1)
        
    else:
        khoang_cach = '-' * (2*i -1)
        dong_i = le_trai + ten_cay[i] + khoang_cach + ten_cay[i]
        lst_cay.append(dong_i)


lst_color = ["\033[38;2;190;0;255m",
             "\033[38;2;0;255;255m",
             "\033[38;2;0;255;90m",
             "\033[38;2;255;40;40m",
             "\033[38;2;255;20;147m",
             "\033[38;2;150;0;255m",
             "\033[38;2;200;255;255m",
             "\033[38;2;220;255;0m",
]

#thân cây

lst_than = []
do_rong_max = len(lst_cay[-1])
than_cay_chua_can = "|" + " " + "|"
do_rong_than = len(than_cay_chua_can)
khoang_trang_can = (do_rong_max - do_rong_than) // 2
#print(khoang_trang_can)
khoang_trang = " " * khoang_trang_can 
than_cay = "|"

do_rong = ' '*3
thancay_dong1 = (khoang_trang+than_cay+do_rong+than_cay)
full_than = (thancay_dong1 + '\n') * so_dong_than_cay
#than_day_du =  (f"\033[38;2;255;0;180m{full_than}\033[0m")
#print(than_day_du)
#than_ = full_than.strip().split('\n')
lst_than.append(full_than)


#in ra cây , hiệu ứng led

for a in range(25):
    for dong_ in lst_cay:
        for chu in dong_:
            if chu != ' ' and random.random() < 0.6 :
                color = random.choice(lst_color)
                print(f"{color}{chu}\033[0m",end='',  flush = True)
            else:
                print(f"\033[38;2;57;255;20m{chu}\033[0m", end = '', flush = True)
        print()

    for than1 in lst_than:
        if than1 != " " and random.random() < 0.4:
            color = random.choice(lst_color)
            print(f"{color}{than1}\033[0m",end='',  flush = True)
        else:
            print(f"\033[38;2;210;140;50m{than1}\033[0m", end = '', flush = True)
        print()
                          
    time.sleep(0.4)
    print("\033[H\033[J", end='')
    


