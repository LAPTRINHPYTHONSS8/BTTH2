def main():
    # Khởi tạo các biến lưu trữ trạng thái dữ liệu sản phẩm toàn cục trong phiên chạy
    shop_name = ""
    product_name = ""
    product_description = ""
    product_category = ""
    keywords_list = []
    promo_codes_list = []  # Danh sách lưu trữ các mã giảm giá hợp lệ đã nhập

    while True:
        # Hiển thị Menu hệ thống
        print("\n" + "="*20 + " SHOPEE PRODUCT MANAGEMENT SYSTEM " + "="*20)
        print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
        print("2. Chuẩn hóa tên Shop")
        print("3. Kiểm tra mã giảm giá hợp lệ")
        print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
        print("5. Thoát chương trình")
        print("="*74)
        
        user_choice = input("Mời bạn chọn chức năng (1-5): ").strip()

        # Bẫy 4 — Nhập lựa chọn menu không phải là số (chữ cái, ký tự đặc biệt, số thập phân)
        if not user_choice.isdigit():
            print("❌ Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập lại một số nguyên!")
            continue

        choice = int(user_choice)

        # Bẫy 3 — Nhập lựa chọn menu không hợp lệ (không nằm trong khoảng từ 1 đến 5)
        if choice < 1 or choice > 5:
            print("❌ Lỗi: Lựa chọn không nằm trong phạm vi từ 1 đến 5. Vui lòng chọn lại!")
            continue

        # CHỨC NĂNG 1: Nhập dữ liệu sản phẩm và xem báo cáo thống kê
        if choice == 1:
            raw_shop_name = input("Nhập tên shop: ")
            # Bẫy 1 — Tên Shop rỗng hoặc chỉ chứa khoảng trắng
            if not raw_shop_name.strip():
                print("❌ Lỗi: Tên shop không được bỏ trống")
                continue

            raw_product_name = input("Nhập tên sản phẩm: ")

            raw_description = input("Nhập mô tả sản phẩm: ")
            # Bẫy 2 — Nhập mô tả sản phẩm rỗng hoặc chỉ chứa khoảng trắng
            if not raw_description.strip():
                print("❌ Lỗi: Mô tả sản phẩm không được rỗng")
                continue

            raw_category = input("Nhập danh mục sản phẩm: ")
            raw_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

            # Lưu trữ dữ liệu gốc vào bộ nhớ hệ thống để dùng cho các chức năng sau
            shop_name = raw_shop_name
            product_name = raw_product_name
            product_description = raw_description
            product_category = raw_category
            
            # Xử lý chuẩn hóa danh sách từ khóa tìm kiếm
            if raw_keywords.strip():
                keywords_list = [k.strip() for k in raw_keywords.split(",") if k.strip()]
            else:
                keywords_list = []

            # Tiến hành chuẩn hóa dữ liệu đầu ra để hiển thị báo cáo
            clean_shop = shop_name.strip()
            clean_product = product_name.strip().title()
            clean_desc = product_description.strip()
            desc_length = len(clean_desc)
            
            # Chuẩn hóa khoảng trắng dư thừa trong danh mục và chuyển thành chữ thường
            clean_category = " ".join(product_category.split()).lower()

            print("\n📊 --- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
            print(f"+ Tên shop (loại bỏ khoảng trắng đầu/cuối): '{clean_shop}'")
            print(f"+ Tên sản phẩm (viết hoa chữ cái đầu mỗi từ): '{clean_product}'")
            print(f"+ Mô tả sản phẩm (loại bỏ khoảng trắng đầu/cuối): '{clean_desc}'")
            print(f"+ Độ dài mô tả sản phẩm: {desc_length} ký tự")
            print(f"+ Danh mục sản phẩm (chuẩn hóa khoảng trắng + chữ thường): '{clean_category}'")
            print(f"+ Danh sách từ khóa sau khi chuẩn hóa: {keywords_list}")
            print(f"+ Số lượng từ khóa tìm kiếm: {len(keywords_list)}")
            print(f"+ Mô tả sản phẩm chuyển sang chữ thường: '{clean_desc.lower()}'")
            print(f"+ Mô tả sản phẩm chuyển sang chữ hoa: '{clean_desc.upper()}'")

        # CHỨC NĂNG 2: Chuẩn hóa tên Shop
        elif choice == 2:
            if not shop_name.strip():
                print("⚠️ Cảnh báo: Dữ liệu tên shop hiện đang trống. Vui lòng chạy Chức năng 1 trước!")
                continue

            # Bước 1: Loại bỏ khoảng trắng đầu cuối
            normalized_shop = shop_name.strip()
            
            # Bước 2: Chuyển toàn bộ thành chữ thường và thay khoảng trắng giữa các từ bằng dấu gạch ngang '-'
            # Sử dụng .split() và .join() giúp xử lý triệt để trường hợp có nhiều khoảng trắng thừa ở giữa các từ
            normalized_shop = "-".join(normalized_shop.lower().split())
            
            # Bước 3: Thêm tiền tố 'shop-' ở đầu nếu chưa có
            if not normalized_shop.startswith("shop-"):
                normalized_shop = f"shop-{normalized_shop}"

            print("\n🔄 --- CHUẨN HÓA TÊN SHOP ---")
            print(f"Tên shop ban đầu: '{shop_name}'")
            print(f"Tên shop sau khi được chuẩn hóa: '{normalized_shop}'")

        # CHỨC NĂNG 3: Kiểm tra mã giảm giá hợp lệ
        elif choice == 3:
            promo_code = input("Nhập mã giảm giá cần kiểm tra: ")

            # Quy tắc 1: Mã giảm giá không được rỗng
            if not promo_code.strip():
                print("❌ Lỗi: Mã giảm giá không được rỗng!")
            # Quy tắc 2: Mã giảm giá không được chứa khoảng trắng
            elif " " in promo_code:
                print("❌ Lỗi: Mã giảm giá không được chứa khoảng trắng!")
            # Quy tắc 3: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự
            elif len(promo_code) < 6 or len(promo_code) > 12:
                print(f"❌ Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự! (Mã vừa nhập dài: {len(promo_code)} ký tự)")
            # Quy tắc 4: Mã giảm giá phải được viết hoa toàn bộ
            elif not promo_code.isupper():
                print("❌ Lỗi: Mã giảm giá phải được viết hoa toàn bộ!")
            # Quy tắc 5: Mã giảm giá chỉ được chứa chữ cái và chữ số
            elif not promo_code.isalnum():
                print("❌ Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số (không chứa ký tự đặc biệt)!")
            # Quy tắc 6: Mã giảm giá phải bắt đầu bằng chuỗi SALE
            elif not promo_code.startswith("SALE"):
                print("❌ Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi 'SALE'!")
            else:
                print("✅ Mã giảm giá hợp lệ")
                # Thêm mã giảm giá vào danh sách quản lý hiện tại
                promo_codes_list.append(promo_code)
                print(f"→ Danh sách mã giảm giá hiện tại: {promo_codes_list}")

        # CHỨC NĂNG 4: Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
        elif choice == 4:
            if not product_description.strip():
                print("⚠️ Cảnh báo: Dữ liệu mô tả sản phẩm đang trống. Vui lòng chạy Chức năng 1 trước!")
                continue

            search_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")

            # Kiểm tra từ khóa cần tìm có tồn tại trong mô tả sản phẩm không
            if search_keyword in product_description:
                # Đếm số lần từ khóa cần tìm xuất hiện
                occurrence_count = product_description.count(search_keyword)
                
                # Thực hiện thay thế bằng từ khóa mới
                updated_description = product_description.replace(search_keyword, replace_keyword)
                
                # Cập nhật lại mô tả mới vào hệ thống
                product_description = updated_description
                
                print("\n✏️ --- KẾT QUẢ TÌM KIẾM & THAY THẾ ---")
                print(f"Số lần xuất hiện của từ khóa: {occurrence_count}")
                print(f"Mô tả sau khi thay thế:\n{updated_description}")
            else:
                print(f"❌ Thông báo: Không tìm thấy từ khóa '{search_keyword}' trong mô tả sản phẩm.")

        # CHỨC NĂNG 5: Thoát chương trình
        elif choice == 5:
            print("\n👋 Thoát chương trình")
            break

if __name__ == "__main__":
    main()