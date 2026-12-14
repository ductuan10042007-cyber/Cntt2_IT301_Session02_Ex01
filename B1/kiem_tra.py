
from tra_cuu import find_order


def test_find_middle_order():
    orders = [
        {"code": "DH1001", "status": "Đang giao"},
        {"code": "DH1002", "status": "Đã giao"},
        {"code": "DH1003", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "status": "Đang giao"},
    ]

    assert find_order(orders, "DH1002") == (1, 2)


def test_find_last_order():
    orders = [
        {"code": "DH1001", "status": "Đang giao"},
        {"code": "DH1002", "status": "Đã giao"},
        {"code": "DH1003", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "status": "Đang giao"},
    ]

    assert find_order(orders, "DH1004") == (3, 4)


def test_order_not_found():
    orders = [
        {"code": "DH1001", "status": "Đang giao"},
        {"code": "DH1002", "status": "Đã giao"},
        {"code": "DH1003", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "status": "Đang giao"},
    ]

    assert find_order(orders, "DH9999") == (None, 4)


def test_empty_list():
    assert find_order([], "DH1001") == (None, 0)


def test_cancelled_order():
    orders = [
        {"code": "DH0901", "status": "Đã giao"},
        {"code": "DH0902", "status": "Đã hủy"},
        {"code": "DH0903", "status": "Đang giao"},
    ]

    assert find_order(orders, "DH0903") == (2, 3)
    assert find_order(orders, "DH0902") == (None, 3)


if __name__ == "__main__":
    tests = [
        test_find_middle_order,
        test_find_last_order,
        test_order_not_found,
        test_empty_list,
        test_cancelled_order,
    ]

    for test in tests:
        test()
        print(test.__name__, "PASSED")

    print("Tất cả 5 mục kiểm tra đều đạt!")
