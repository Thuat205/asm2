from app import *
them_san_pham = []
print("--- HỆ THỐNG QUẢN LÝ SẢN PHẨM ---")
print("1. Tim kiem san pham")
print("2. Thêm sản phẩm")
print("3. Hiển thị danh sách")
print("4. Tìm kiếm")
print("5. Lưu và Thoát")
while True: 
        khach_hang = input("chon chuc nang tu 1 den 5: ")
        if  khach_hang == "1" : 
         name = input(" ten san pham: ")
         gia = int(input("gia san pham() "))
         number = input("so luong san pham() ")
         print(" Da hien san pham",  "cua ban")
        elif khach_hang == "0" : 
         update_app(them_san_pham)
        elif khach_hang == "2": 
         print(" Da them san pham")
        elif khach_hang == "3" : 
         print("danh sach san pham cua ban")
        elif khach_hang == "4": 
         print(" tim thay ket qua")   
        elif khach_hang == "5": 
          print("Da luu du lieu.Cam On")
          break
        else: 
          print("khong tim thay ket qua, xin vui long nhap lai " )
