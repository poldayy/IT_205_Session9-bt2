# sau khi express_orders.insert(0, "GE100-FAST") thì đơn hàng hỏa tốc sẽ được chèn vào đầu danh sách
# các phần tử cũ sẽ bị đẩy sang phải 1 vị trí
# GE102-WRONG ban đầu ở index 1 nhưng sau khi insert sẽ nằm ở index 2
# express_orders[1] = "GE102-UPDATED" bị sai vì index 1 lúc này là GE101
# muốn sửa đúng GE102-WRONG thì phải dùng express_orders[2] = "GE102-UPDATED"
# nếu muốn xóa đúng đơn hàng bị hủy thì nên dùng remove("GE103-CANCEL") để xóa theo giá trị
# phương thức pop() có tác dụng lấy ra và xóa phần tử tại vị trí chỉ định
# nếu không truyền index thì pop() mặc định lấy phần tử cuối cùng của danh sách
# current_order bị sai vì pop() đã lấy GE104 thay vì lấy đơn hàng đầu tiên
# muốn lấy đơn hàng hỏa tốc để giao trước thì phải dùng pop(0)

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)