import time
from unittest.mock import Mock, patch

from ..schedulers import BaseScheduler, HeapEventType, is_numeric_value


def test_is_numeric_value_int_returns_true():
    assert is_numeric_value(5) is True


def test_is_numeric_value_float_returns_true():
    assert is_numeric_value(3.14) is True


def test_is_numeric_value_zero_returns_true():
    assert is_numeric_value(0) is True


def test_is_numeric_value_negative_returns_true():
    assert is_numeric_value(-1) is True


def test_is_numeric_value_bool_returns_false():
    assert is_numeric_value(True) is False
    assert is_numeric_value(False) is False


def test_is_numeric_value_string_returns_false():
    assert is_numeric_value("5") is False


def test_is_numeric_value_none_returns_false():
    assert is_numeric_value(None) is False


def test_is_numeric_value_list_returns_false():
    assert is_numeric_value([1]) is False


def test_heap_event_type_fields():
    # given
    entry = Mock()

    # when
    event = HeapEventType(time=123.0, priority=1, entry=entry)

    # then
    assert event.time == 123.0
    assert event.priority == 1
    assert event.entry is entry


def test_heap_event_type_indexing():
    # given
    entry = Mock()
    event = HeapEventType(time=1.0, priority=2, entry=entry)

    # then
    assert event[0] == 1.0
    assert event[1] == 2
    assert event[2] is entry


def _make_scheduler(max_interval=300):
    scheduler = BaseScheduler.__new__(BaseScheduler)
    scheduler.max_interval = max_interval
    scheduler._heap = None
    scheduler.old_schedulers = None
    scheduler.schedule = {}
    scheduler.producer = Mock()
    scheduler.adjust = lambda x: x
    return scheduler


def test_tick_returns_max_interval_when_heap_is_empty():
    # given
    scheduler = _make_scheduler(max_interval=300)
    scheduler._heap = []
    scheduler.old_schedulers = {}

    # when
    result = scheduler.tick()

    # then
    assert result == 300


def test_tick_populates_heap_when_none():
    # given
    scheduler = _make_scheduler(max_interval=300)
    scheduler._heap = None

    # when
    with patch.object(scheduler, "populate_heap") as mock_pop:
        scheduler._heap = []
        result = scheduler.tick()

    # then
    assert result == 300
    mock_pop.assert_called_once()


def test_tick_schedules_due_entry():
    # given
    scheduler = _make_scheduler(max_interval=300)
    entry = Mock()
    entry.name = "test-task"
    next_entry = Mock()

    scheduler.old_schedulers = {}
    scheduler._heap = [HeapEventType(time=time.time() - 10, priority=1, entry=entry)]
    scheduler.is_due = Mock(return_value=(True, 60.0))
    scheduler.reserve = Mock(return_value=next_entry)
    scheduler.apply_entry = Mock()
    scheduler._when = Mock(return_value=time.time() + 60)

    # when
    result = scheduler.tick()

    # then
    scheduler.is_due.assert_called_once_with(entry)
    scheduler.reserve.assert_called_once_with(entry)
    scheduler.apply_entry.assert_called_once_with(entry, producer=scheduler.producer)
    assert result <= 60.0
    assert len(scheduler._heap) == 1


def test_tick_skips_entry_not_yet_due():
    # given
    scheduler = _make_scheduler(max_interval=300)
    entry = Mock()

    scheduler.old_schedulers = {}
    scheduler._heap = [HeapEventType(time=time.time() + 100, priority=1, entry=entry)]
    scheduler.is_due = Mock()

    # when
    result = scheduler.tick()

    # then
    scheduler.is_due.assert_not_called()
    assert result <= 100


def test_tick_returns_capped_at_max_interval():
    # given
    scheduler = _make_scheduler(max_interval=30)
    entry = Mock()
    entry.name = "test-task"

    scheduler.old_schedulers = {}
    scheduler._heap = [HeapEventType(time=time.time() - 1, priority=1, entry=entry)]
    scheduler.is_due = Mock(return_value=(False, 500.0))

    # when
    result = scheduler.tick()

    # then
    assert result == 30


def test_tick_adjust_non_numeric_falls_back_to_max_interval():
    # given
    scheduler = _make_scheduler(max_interval=60)
    scheduler.adjust = lambda x: "not-a-number"

    entry = Mock()
    entry.name = "task"
    scheduler.old_schedulers = {}
    scheduler._heap = [HeapEventType(time=time.time() - 1, priority=1, entry=entry)]
    scheduler.is_due = Mock(return_value=(False, 10.0))

    # when
    result = scheduler.tick()

    # then
    assert result == 60
