# input 
# số lượng phòng : int
# số hàng hoăc số ghế : int 
# output 
# hình minh họa số hàng , ghế của lớp hợp lệ 

# dùng vòng lặp lồng nhau để xếp số hàng và cột 
# pseudocode:
#     số lớp => check >0
#     số hàng => check>0
#     số ghế => check>0
#     nếu thỏa mãn thì hiển thị sơ đồ 
#     code 

room = int(input('Nhập số lượng phòng học: '))

if room > 0:

    for i in range(1, room + 1):

        print(f'\n--- Phòng {i} ---')

        row = int(input('Nhập số lượng hàng: '))
        chair = int(input('Nhập số lượng ghế: '))

        if row > 10 or chair > 10:
            print('Phòng quá lớn. Dừng nhập dữ liệu')
            break
        elif row > 0 and chair > 0:

            for j in range(1, row + 1):

                for k in range(1, chair + 1):
                    print("*", end=" ")

                print()

        else:
            print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này')
            continue

else:
    print('Số lượng phòng không hợp lệ')