from unittest.mock import Mock

import pytest
from celery.schedules import BaseSchedule

from ..customschedule import CustomSchedule


def test_init_stores_schedule_and_import_path():
    # given
    schedule = Mock(spec=BaseSchedule)
    import_path = "my_pkg.scheduler.my_scheduler"

    # when
    custom = CustomSchedule(import_path=import_path, schedule=schedule)

    # then
    assert custom.schedule is schedule
    assert custom.import_path == import_path


def test_init_raises_on_empty_import_path():
    # given
    schedule = Mock(spec=BaseSchedule)

    # when / then
    with pytest.raises(ValueError, match="Missing import path"):
        CustomSchedule(import_path="", schedule=schedule)


def test_remaining_estimate_delegates_to_inner_schedule():
    # given
    inner = Mock(spec=BaseSchedule)
    inner.remaining_estimate.return_value = 42.0
    custom = CustomSchedule(import_path="some.path", schedule=inner)
    last_run = Mock()

    # when
    result = custom.remaining_estimate(last_run)

    # then
    assert result == 42.0
    inner.remaining_estimate.assert_called_once_with(last_run)


def test_is_due_delegates_to_inner_schedule():
    # given
    inner = Mock(spec=BaseSchedule)
    inner.is_due.return_value = (True, 30.0)
    custom = CustomSchedule(import_path="some.path", schedule=inner)
    last_run = Mock()

    # when
    result = custom.is_due(last_run)

    # then
    assert result == (True, 30.0)
    inner.is_due.assert_called_once_with(last_run)
