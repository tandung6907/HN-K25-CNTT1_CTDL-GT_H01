"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    for ma in ["BH-111", "BH-222", "BH-333"]:
        q.enqueue(ma)
    assert q.roi_hang("BH-333") is True
    assert q.to_list() == ["BH-111", "BH-222"]
    assert q.size() == 2
    assert q.tail.value == "BH-222"       # tail phải lùi về node trước
    assert q.tail.next is None
    q.enqueue("BH-444")                    # thêm sau khi rời phải nối đúng
    assert q.to_list() == ["BH-111", "BH-222", "BH-444"]


def test_roi_may_dau_hang():
    q = LinkedQueue()
    for ma in ["BH-111", "BH-222", "BH-333"]:
        q.enqueue(ma)
    assert q.roi_hang("BH-111") is True
    assert q.to_list() == ["BH-222", "BH-333"]
    assert q.size() == 2
    assert q.head.value == "BH-222"
    assert q.dequeue() == "BH-222"
