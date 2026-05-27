total_revenue = 0
total_invoice = 0
number_invoices = 0
while True:
    value_invoice = int(input(f"Khách hàng {total_invoice + 1} - Nhập giá trị hóa đơn:  "))
    total_invoice +=1
    total_revenue += value_invoice
    if value_invoice >=1000000:
        number_invoices += 1
    continuee = input("Có muốn nhập tiếng không(C/K): ")
    if continuee == "K" or continuee == "k":
        break
    print()
    print("Báo cáo doanh thu cuối ngày rikkei store")
if total_invoice > 0:
        print(f"Tổng số hóa đơn đã xử lý: {total_invoice} hóa đơn.")
        print(f"Tổng só doanh thu ngày hôm nay: {total_revenue:,} VND. ")
        print(f"Số hóa đơn lớn hơn(>=1,000,000 VND): {number_invoices} hóa đơn.")
        ratio = (total_invoice / total_revenue) * 100
        print(f"Tỷ lệ hóa đơn lớn đạt: {ratio:.1f}% trên tổng số đơn hàng")
else:
    print("Hệ thống đóng cửa. Chưa có hóa đơn nào được xử lý trong ca này")
