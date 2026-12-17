"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("M01")
    q.enqueue("M02")
    q.enqueue("M03")

    ket_qua = q.roi_hang("M03")
    q.enqueue("M04")

    assert ket_qua is True
    assert q.to_list() == ["M01", "M02", "M04"]
    assert q.tail.value == "M04"
    assert q.size() == 3


def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("M01")
    q.enqueue("M02")

    ket_qua = q.roi_hang("M01")
    may_tiep_theo = q.dequeue()

    assert ket_qua is True
    assert may_tiep_theo == "M02"
    assert q.size() == 0
    assert q.is_empty() is True