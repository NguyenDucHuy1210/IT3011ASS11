"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


def test_em_note_preserves_chronological_order_and_bounded_log():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert list(room.log) == ["SU_CO HV2001", "SU_CO HV2002"]
    for i in range(6):
        note(room, f"SU_CO HV{i}")
    assert list(room.log) == [f"SU_CO HV{i}" for i in range(1, 6)]


def test_em_peek_empty_queue_returns_none():
    assert peek_next(room_waiting([])) is None


def test_em_move_preserves_order_and_clears_queue():
    room = room_waiting(["HV1", "HV2", "HV3"])
    assert move_all_to_backup(room) == ["HV1", "HV2", "HV3"]
    assert list(room.waiting) == []
    assert move_all_to_backup(room) == []


def test_em_waiting_position_edges():
    room = room_waiting([])
    assert waiting_position(room, "HV1") is None
    room.waiting.extend(["HV1", "HV2", "HV1"])
    assert waiting_position(room, "HV1") == 1
    assert waiting_position(room, "HV2") == 2
