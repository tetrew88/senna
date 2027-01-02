"""extra import"""
import unittest

"""core imports"""
from classes.timers.timer import *
from tests.commons.commonClassTests_u import *

class Test_timer_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Timer

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                countdown
                clock changed
                remaining text
                update and from_dict
    """

    coreClass = Timer
    def setUp(self):
        self.instance = Timer(timerName="pasta", timerDuration=600, id=1, readOnly=False)

    def set_remaining_time(self, seconds):
        """
            method used for place the end of the running timer, without waiting
        """
        self.instance.timerEndDate = TimeTool.datetime_to_iso_format(TimeTool.add_duration(TimeTool.get_current_utc_datetime(), seconds=seconds), useUtc=True)

    def test_creation(self):
        timer = Timer()
        assert (timer.timerName, timer.timerDuration, timer.timerState, timer.timerEndDate, timer.timerPausedTime) == ("", 60, "ready", "", 0)
        assert (timer.isConform, self.instance.isConform, "timerDuration: 600" in str(self.instance)) == (True, True, True)

    def test_attributes(self):
        values = {
            "timerName": (["tea", "", "x" * 50], [1, None, "x" * 51, "two\nlines"]),
            "timerDuration": ([1, 86400], [0, -1, 86401, True, 1.5, "1", None]),
            "timerState": (["ready", "running", "paused", "finished"], ["", "other", None, 1]),
            "timerEndDate": (["2027-01-02T05:00:00+00:00", ""], ["tomorrow", None, 1]),
            "timerPausedTime": ([0, 12.5, 86400], [-1, 86401, True, "1", None, float("nan")])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(Timer(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    Timer(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(Timer(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", "two\nlines")
            assert (self.instance.isConform, self.instance.to_dict()) == (False, {})
            setattr(self.instance, f"_{name}", backup)

        assert self.instance.isConform == True

    def test_countdown(self):
        assert (self.instance.get_remaining_time(), self.instance.pause(), self.instance.finish()) == (600, False, False)
        assert (self.instance.start(), self.instance.start(), self.instance.timerState) == (True, False, "running")
        assert 590 < self.instance.get_remaining_time() <= 600
        self.set_remaining_time(100)
        assert (self.instance.finish(), self.instance.pause(), self.instance.timerState, self.instance.timerEndDate) == (False, True, "paused", "")
        assert 90 < self.instance.get_remaining_time() <= 100
        # the time left is kept after the pause
        assert self.instance.start() == True
        assert 90 < self.instance.get_remaining_time() <= 100
        self.set_remaining_time(-5)
        assert (self.instance.get_remaining_time(), self.instance.is_time_over(), self.instance.finish()) == (0, True, True)
        assert (self.instance.timerState, self.instance.get_remaining_time(), self.instance.is_time_over()) == ("finished", 0, False)
        # a finished timer starts again from its complete duration
        assert (self.instance.start(), self.instance.get_remaining_time() > 590) == (True, True)
        assert (self.instance.reset(), self.instance.timerState, self.instance.get_remaining_time()) == (True, "ready", 600)
        locked = Timer()
        assert (locked.start(), locked.pause(), locked.reset(), locked.finish()) == (False, False, False, False)

    def test_clock_changed(self):
        assert self.instance.start() == True
        # the clock of the computer was put back of one day
        self.set_remaining_time(86400)
        assert self.instance.get_remaining_time() == 600
        # running timer without end: finished rather than without end
        self.instance.timerEndDate = ""
        assert self.instance.is_time_over() == True

    def test_remaining_text(self):
        for seconds, text in ((1, "0:01"), (60, "1:00"), (599, "9:59"), (3600, "1:00:00"), (3725, "1:02:05")):
            assert Timer(timerDuration=seconds).get_remaining_text() == text
        assert Timer(timerState="paused", timerPausedTime=0.2).get_remaining_text() == "0:01"
        assert Timer(timerState="finished").get_remaining_text() == "0:00"

    def test_update_and_from_dict(self):
        assert self.instance.update({"timerName": "tea", "timerDuration": 180}) == True
        data = self.instance.to_dict()
        timer = Timer(readOnly=False)
        assert (timer.from_dict(data), timer.timerName, timer.timerDuration) == (True, "tea", 180)
        assert (timer.from_dict({**data, "timerDuration": 0}), timer.from_dict(1), timer.timerDuration) == (False, False, 180)
        assert (Timer().update({"timerName": "x"}), self.instance.update(1)) == (False, False)
