"""extra import"""
import unittest
from datetime import datetime
from datetime import timezone
from unittest import mock

"""core imports"""
from classes.childModes.childMode import *
from tests.commons.commonClassTests_u import *

class Test_childMode_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ChildMode

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                items
                daily time
                hours
                given time
                update and from_dict
    """

    coreClass = ChildMode
    def setUp(self):
        self.instance = ChildMode(childModeUserName="lea", childModeItems=["application:Minuteur"], childModeDailyTime=60, childModeWeekendTime=120, id=1, readOnly=False)

    def set_clock(self, text: str):
        """
            method used for choose the local date of the computer, example: "2027-01-04 19:30" (a monday)
        """
        localDatetime = datetime.strptime(text, "%Y-%m-%d %H:%M").astimezone()
        utcDatetime = localDatetime.astimezone(timezone.utc)

        for patcher in (mock.patch.object(ChildMode, "get_local_datetime", return_value=localDatetime), mock.patch.object(TimeTool, "get_current_utc_datetime", return_value=utcDatetime)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_creation(self):
        childMode = ChildMode()
        assert (childMode.childModeUserName, childMode.childModeState, childMode.childModeHomeIsSimple, childMode.childModeItems) == ("", "enabled", True, [])
        assert (childMode.childModeDailyTime, childMode.childModeWeekendTime, childMode.childModeStartHour, childMode.childModeEndHour) == (0, 0, "", "")
        assert (childMode.childModeUsedDay, childMode.childModeUsedTime, childMode.childModeAllowedUntil) == ("", 0, "")
        assert (childMode.isConform, self.instance.isConform, "childModeUserName: lea" in str(self.instance)) == (True, True, True)
        assert childMode.childModeItems is not ChildMode().childModeItems

    def test_attributes(self):
        values = {
            "childModeUserName": (["tom", ""], [1, None]),
            "childModeState": (["enabled", "disabled"], ["", "other", None, 1]),
            "childModeHomeIsSimple": ([True, False], [1, None, "True"]),
            "childModeItems": ([[], ["a", "b"]], [None, "a", [1], [""], ["a", "a"], ["two\nlines"], [str(number) for number in range(MAX_CHILD_MODE_ITEMS + 1)]]),
            "childModeDailyTime": ([0, 1440], [-1, 1441, True, 1.5, "1", None]),
            "childModeWeekendTime": ([0, 1440], [-1, 1441, True, 1.5, "1", None]),
            "childModeStartHour": (["", "00:00", "23:59"], ["24:00", "7:30", "12:60", "12:30\n", None, 1]),
            "childModeEndHour": (["", "00:00", "23:59"], ["24:00", "7:30", "12:60", "12:30\n", None, 1]),
            "childModeUsedDay": (["2028-02-29", ""], ["2027-02-29", None, 1]),
            "childModeUsedTime": ([0, 12.5], [-1, True, "1", None, float("nan"), float("inf")]),
            "childModeAllowedUntil": (["2027-01-02T05:00:00+00:00", ""], ["tomorrow", None, 1])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(ChildMode(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)

                # None: value by default of the list
                if name != "childModeItems" or value is not None:
                    with self.assertRaises(TypeError):
                        ChildMode(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(ChildMode(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", b"bad")
            assert (self.instance.isConform, self.instance.to_dict()) == (False, {})
            setattr(self.instance, f"_{name}", backup)

        assert self.instance.isConform == True

    def test_items(self):
        assert (self.instance.is_item_allowed("application:Minuteur"), self.instance.is_item_allowed("page:mods")) == (True, False)
        self.instance.childModeHomeIsSimple = False
        assert self.instance.is_item_allowed("page:mods") == True
        assert self.instance.update({"childModeHomeIsSimple": True, "childModeState": "disabled"}) == True
        assert (self.instance.is_item_allowed("page:mods"), self.instance.is_enabled()) == (True, False)

    def test_daily_time(self):
        self.set_clock("2027-01-04 15:00")
        assert (self.instance.get_today_time(), self.instance.get_remaining_time(), self.instance.get_refusal_reason()) == (60, 3600, "")
        assert (self.instance.add_used_time(3000), self.instance.add_used_time(-1), self.instance.add_used_time("1")) == (True, False, False)
        assert (self.instance.get_used_time(), self.instance.get_remaining_time()) == (3000, 600)
        assert (self.instance.add_used_time(700), self.instance.get_remaining_time(), self.instance.get_refusal_reason()) == (True, 0, "childTime")
        # the clock is put back: nothing is given
        self.set_clock("2027-01-03 15:00")
        assert (self.instance.get_used_time(), self.instance.add_used_time(10), self.instance.childModeUsedDay) == (3700, True, "2027-01-04")
        # the next day, then the weekend
        self.set_clock("2027-01-05 00:10")
        assert (self.instance.get_used_time(), self.instance.get_remaining_time()) == (0, 3600)
        self.set_clock("2027-01-09 10:00")
        assert (self.instance.get_today_time(), self.instance.get_remaining_time()) == (120, 7200)
        self.instance.childModeWeekendTime = 0
        assert (self.instance.get_remaining_time(), self.instance.get_refusal_reason()) == (-1, "")
        self.instance.childModeState = "disabled"
        self.set_clock("2027-01-04 15:00")
        assert self.instance.get_remaining_time() == -1
        assert ChildMode().add_used_time(1) == False

    def test_hours(self):
        self.instance.childModeDailyTime = 0
        # start, end, hour now, time left in minutes
        cases = [("08:00", "20:00", "07:59", 0), ("08:00", "20:00", "08:00", 720), ("08:00", "20:00", "19:30", 30), ("08:00", "20:00", "20:00", 0), ("", "20:00", "00:00", 1200), ("08:00", "", "23:00", 60), ("20:00", "07:00", "23:00", 480), ("20:00", "07:00", "06:00", 60), ("20:00", "07:00", "12:00", 0), ("", "", "12:00", None)]

        for start, end, hour, minutes in cases:
            assert self.instance.update({"childModeStartHour": start, "childModeEndHour": end}) == True
            self.set_clock(f"2027-01-04 {hour}")
            awaitedTime = -1 if minutes is None else minutes * 60
            assert (self.instance.get_remaining_time(), self.instance.get_refusal_reason()) == (awaitedTime, "childHours" if minutes == 0 else "")

        # the shortest of the two limits
        self.instance.update({"childModeStartHour": "08:00", "childModeEndHour": "20:00", "childModeDailyTime": 60})
        self.set_clock("2027-01-04 19:30")
        assert self.instance.get_remaining_time() == 1800
        self.set_clock("2027-01-04 12:00")
        assert self.instance.get_remaining_time() == 3600

    def test_given_time(self):
        self.set_clock("2027-01-04 15:00")
        assert self.instance.add_used_time(3600) == True
        assert (self.instance.give_time(15), self.instance.get_remaining_time(), self.instance.get_refusal_reason()) == (True, 900, "")
        # added to what is left
        assert (self.instance.give_time(15), self.instance.get_given_time()) == (True, 1800)
        self.set_clock("2027-01-04 15:31")
        assert (self.instance.get_given_time(), self.instance.get_refusal_reason()) == (0, "childTime")
        assert (self.instance.give_time(0), self.instance.give_time(-1), self.instance.give_time("1"), self.instance.give_time(1441), ChildMode().give_time(1)) == (False, False, False, False, False)
        # no limit: nothing to give
        self.instance.childModeDailyTime = 0
        assert self.instance.give_time(15) == False

    def test_update_and_from_dict(self):
        assert self.instance.update({"childModeDailyTime": 30, "childModeEndHour": "20:00"}) == True
        data = self.instance.to_dict()
        childMode = ChildMode(readOnly=False)
        assert (childMode.from_dict(data), childMode.childModeDailyTime, childMode.childModeEndHour, childMode.childModeItems) == (True, 30, "20:00", ["application:Minuteur"])
        # a bad data: the class takes back its values
        assert (childMode.from_dict({**data, "childModeDailyTime": -1}), childMode.from_dict(1), childMode.childModeDailyTime) == (False, False, 30)
        assert (ChildMode().update({"childModeDailyTime": 1}), self.instance.update(1)) == (False, False)
