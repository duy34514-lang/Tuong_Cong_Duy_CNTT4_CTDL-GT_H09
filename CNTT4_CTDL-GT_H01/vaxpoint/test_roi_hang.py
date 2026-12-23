"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KH01")
    q.enqueue("KH02")
    q.enqueue("KH03")

    assert q.roi_hang("KH03") is True
    assert q.to_list() == ["KH01", "KH02"]
    assert q.size() == 2

    # Kiểm tra con trỏ tail đã được cập nhật đúng về KH02
    q.enqueue("KH04")
    assert q.to_list() == ["KH01", "KH02", "KH04"]
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("KH01")
    q.enqueue("KH02")
    q.enqueue("KH03")

    assert q.roi_hang("KH01") is True
    assert q.to_list() == ["KH02", "KH03"]
    assert q.size() == 2
    assert q.peek() == "KH02"

    # Kiểm tra trường hợp hàng chỉ còn 1 khách rồi rời hàng
    q_mot = LinkedQueue()
    q_mot.enqueue("KH99")
    assert q_mot.roi_hang("KH99") is True
    assert q_mot.is_empty() is True
    assert q_mot.size() == 0
    assert q_mot.to_list() == []
    # Thêm lại sau khi hàng rỗng để chắc chắn tail đã được đặt lại None
    q_mot.enqueue("KH100")
    assert q_mot.to_list() == ["KH100"]
    assert q_mot.size() == 1
