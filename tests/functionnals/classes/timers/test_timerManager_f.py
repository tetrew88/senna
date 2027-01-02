"""extra import"""
import unittest

"""core imports"""
from classes.timers.timerManager import *
from tests.commons.testHelpers.testSharedElements import *

class Test_timerManager_f(SharedElementsTests, unittest.TestCase):
    """
        functional testing class of the TimerManager

            heritage:
                SharedElementsTests

            test list:
                only one program says the end of a timer
                a timer stays right after a restart
    """

    managerClass = TimerManager

    def finish_time(self, timerUuid: str):
        """
            method used for place the end of a running timer in the past, without waiting
        """
        assert self.manager.update_element(timerUuid, {"timerEndDate": "2026-01-01T00:00:00+00:00"}) == True

    def test_functional_two_programs(self):
        other = self.create_shared_manager()
        timerUuid = self.manager.launch_timer("pasta", 600).uuid
        self.finish_time(timerUuid)
        seenTimers = other.get_running_timers()
        assert len(self.manager.finish_timers()) == 1

        # the other program has read the timers just before
        other.get_running_timers = lambda: seenTimers
        assert other.finish_timers() == []
        assert self.get_events_names().count("TimerFinished") == 1

    def test_functional_restart(self):
        timer = self.manager.launch_timer("pasta", 600)
        restartedManager = self.create_shared_manager()
        assert abs(restartedManager.get_timer(timer.uuid).get_remaining_time() - timer.get_remaining_time()) < 2
