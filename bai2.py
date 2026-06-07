import functools
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuot Khong Day-250000-4.8",
    "P03-Ban Phim Co-850000-4.5"
]
def display_labels():
    print(" DANH SACH TEM NHAN ")
    for product in product_list:
        try:
            data = product.split("-")
            if len(data) != 4:
                print(f"Bo qua san pham {data[0]} do sai cau truc du lieu")
                continue
            info = {"code": data[0], "name": data[1],"price": f"{int(data[2]):}","rating": data[3]}
            template = "Ma: {code} | Ten: {name} | Gia: {price} VND | Rating: {rating}"
            print(template.format_map(info))
        except ValueError:
            print(f"Bo qua san pham {data[0]} do gia tien khong hop le")
def sort_products():
    try:
        product_list.sort(
            key=lambda item: (-float(item.split("-")[3]),int(item.split("-")[2])))
        print("--- SAP XEP SAN PHAM ---")
        print("Da sap xep thanh cong")
        for index, product in enumerate(product_list, start=1):
            print(f"{index}. {product}")
    except IndexError:
        print("Du lieu san pham bi thieu truong thong tin")
    except ValueError:
        print("Gia tien hoac rating khong hop le")
def calculate_total_value():
    try:
        prices = []
        for product in product_list:
            data = product.split("-")
            if len(data) != 4:
                print(f"Bo qua san pham {data[0]} do sai cau truc du lieu")
                continue
            prices.append(int(data[2]))
        total = functools.reduce(lambda acc, value: acc + value,prices)
        print("--- TONG GIA TRI KHO ---")
        print(f"Tong gia tri cac mat hang hien tai la: {total:,} VND")
    except ValueError:
        print("Gia tien khong hop le")
def main():
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hien thi tem nhan san pham")
        print("2. Sap xep san pham thong minh")
        print("3. Tinh tong gia tri kho hang")
        print("4. Dong he thong")
        print("================================================")

        choice = input("Chon chuc nang 1-4: ")

        match choice:
            case "1":
                display_labels()

            case "2":
                sort_products()

            case "3":
                calculate_total_value()

            case "4":
                print("thboats")
                break

            case _:
                print("Lua chon khong hop le")


main()