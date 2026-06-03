# Phân tích 
# Chức năng 1 : 
# Input : Không có 
# Output : Chuỗi văn bản (str) liệt kê danh sách hoặc thông báo rỗng 

# Chức năng 2 : Thêm mới 
# Input : pproduct_id (string)
# product_name (string)
# price (string->ép sang Int)
# quantity (string->ép sáng Int)

# Output : Thông báo thành công hoặc thông báo lỗi : "Mã sản phẩm bị trùng ", "Giá/Số lượng không hợp lệ"

# Chức năng 3 : Cập nhật 
# Input : product_id cần sửa (string)
#  Các thông tin mới : name , price,quantity 
 # Output : Cập nhật trực tiếp với list  hoặc báo lỗi : "Không tìm thấy mã sản phẩm cần cập nhật!"
 
 # Chức năng 4 : Xóa 
 # product_id cần xóa (string)
 # Xóa phần tử khỏi list ,hoặc báo lỗi , "không tìm thấy mã sản phẩm cần xóa "
 
 # Chức năng 5 : Thoát 
 # Input : Không có 
 # Output : Chuỗi văn bản : " Thoát chương trình."và dừng vòng lặp 
 
 # Giải pháp 
 # Bẫy 1 : Sử dụng .strip () để xóa khoảng trắng 2 đầu và upper để chuyển thành chữ hoa 
# Bẫy 2  & Bẫy 3 : Duyệt qua product_list bằng vòng lặp for , so sánh product_id đầu vào với từng p["product_id"]
# Bẫy 4 : Sử dụng . isdigit() để kiểm tra chuỗi nhập vào có phải là số hay không 
# Bẫy 5 : Vòng lặp While true . Sử dụng cấu trúc if elif else để bắt chính xác các lựa chọn từ 1 đến 5

# Danh sách sản phẩm ban đầu của hệ thống Yody
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
   
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                print(f"{index}. Mã SP: {product['product_id']} | "
                      f"Tên: {product['product_name']} | "
                      f"Giá: {product['price']} | "
                      f"Số lượng: {product['quantity']}")
                
   
    elif choice == "2":
       
        input_id = input("Nhập mã sản phẩm: ").strip().upper()
        
    
        is_duplicate = False
        for product in product_list:
            if product["product_id"] == input_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue  
            
        input_name = input("Nhập tên sản phẩm: ").strip()
        raw_price = input("Nhập giá sản phẩm: ").strip()
        raw_quantity = input("Nhập số lượng sản phẩm: ").strip()
        
       
        if not (raw_price.isdigit() and raw_quantity.isdigit()):
            print("Giá/Số lượng không hợp lệ")
            continue
            
        input_price = int(raw_price)
        input_quantity = int(raw_quantity)
        
        if input_price <= 0 or input_quantity <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue
            
       
        new_product = {
            "product_id": input_id,
            "product_name": input_name,
            "price": input_price,
            "quantity": input_quantity
        }
        product_list.append(new_product)
        print("Thêm sản phẩm thành công")
        
  
    elif choice == "3":
        input_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
        
        target_product = None
        for product in product_list:
            if product["product_id"] == input_id:
                target_product = product
                break
                
     
        if target_product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            continue
            
        
        new_name = input("Nhập tên sản phẩm mới: ").strip()
        raw_price = input("Nhập giá sản phẩm mới: ").strip()
        raw_quantity = input("Nhập số lượng mới: ").strip()
        
        
        if not (raw_price.isdigit() and raw_quantity.isdigit()):
            print("Giá/Số lượng không hợp lệ")
            continue
            
        new_price = int(raw_price)
        new_quantity = int(raw_quantity)
        
        if new_price <= 0 or new_quantity <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue
            
       
        target_product["product_name"] = new_name
        target_product["price"] = new_price
        target_product["quantity"] = new_quantity
        print("Cập nhật thông tin sản phẩm thành công!")

    elif choice == "4":
        input_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
        
        found_index = -1
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == input_id:
                found_index = i
                break
                
       
        if found_index == -1:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.pop(found_index)
            print("Xóa sản phẩm thành công!")
            
    
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')