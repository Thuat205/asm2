 # from du_lieu import * 
def load_data():
    try: 
        with open("app.json","r",encoding = "utf-8") as f : 
            return load_data(f)
    except:
        return[]  
def save_data(danh_sach): 
    with open("products.json", "w", encoding="utf-8") as f:
        save_data(danh_sach,f,ensure_ascii=False)
        print(" Da luu du lieu ")
def all_app(danh_sach_hien_tai): 
    ma_so = "LT" + str(len(danh_sach_hien_tai) + 1)
    ten = input("nhap ten san pham")
    hang = input("nhap ten hang hoa")
    gia = float(input("nhap gia: "))
    so_luong = int(input("nhap so luong: "))
    moi = { 
        "id":ma_so,
        "name": ten, 
        "brand":hang,
        "price":gia, 
        "stock":so_luong,  
            }
    danh_sach_hien_tai.append(moi)            
    return danh_sach_hien_tai
def update_app(them_san_pham): 
    if len(them_san_pham) == 0: 
        print(" kho hang trong ")
    else: 
        print("--- dang sach san pham --- ")    
        for i in them_san_pham: 
            print(f"Mã: {i['id']} - Tên: {i['name']} - Giá: {i['price']}")
def remove_app (xoa_san_pham): 
    id = input(" nhap ma san pham can xoa ")
    for i in xoa_san_pham: 
        if i["id"] == id : 
            xoa_san_pham.delete(i)
            print(" da xoa san pham ")
            return xoa_san_pham
        print(" Khong tim thay san pham ")
        return xoa_san_pham
def tim_san_pham(ten_can_tim): 
    tu_khoa = input(" nhap ten can tim ")
    for i in ten_can_tim: 
        if tu_khoa.lower() in i["name"].lower(): 
            print(f"tim thay: {i["id"]} - {i["name"]}")
def tat_ca_san_pham(san_pham):
    print("--- danh sach san pham---")
    if len (san_pham) == 0: 
        print ("kho hang trong") 
    else:
        for i in san_pham: 
            print(i)   