"""extra import"""
import unittest

"""core imports"""
from classes.timers.timerManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testSharedElements import *

class Test_timerManager_u(SharedElementsTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the TimerManager

            heritage:
                SharedElementsTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                launch
                pause, start, reset, remove
                finish
    """

    coreClass = TimerManager
    managerClass = TimerManager
    def setUp(self):
        SharedElementsTests.setUp(self)
        self.instance = self.manager

    def finish_time(self, timerUuid: str):
        """
            method used for place the end of a running timer in the past, without waiting
        """
        assert self.manager.update_element(timerUuid, {"timerEndDate": "2026-01-01T00:00:00+00:00"}) == True

    def test_creation(self):
        assert (self.instance.managerName, self.instance.isConform, self.instance.get_timers(), self.instance.finish_timers()) == ("timers", True, [], [])
        assert (self.instance.get_element_class(), self.instance.get_max_elements_count()) == (Timer, MAX_TIMERS)

    def test_launch(self):
        timer = self.instance.launch_timer("pasta", 600)
        assert (timer.timerName, timer.timerState, self.instance.get_timer(timer.uuid).timerEndDate) == ("pasta", "running", timer.timerEndDate)
        assert self.get_events_names() == ["TimerRegistered", "TimerStarted"]
        assert self.instance.launch_timer("egg", 180).uuid == self.instance.get_running_timers()[0].uuid
        self.get_events_names()
        assert (self.instance.launch_timer("bad", 0), self.instance.launch_timer("two\nlines", 60), self.get_events_names()) == (None, None, ["FailedRegisterTimer", "FailedRegisterTimer"])

    def test_actions(self):
        timerUuid = self.instance.launch_timer("pasta", 600).uuid
        self.receivedEvents.clear()
        assert (self.instance.pause_timer(timerUuid), self.instance.pause_timer(timerUuid), self.instance.start_timer(timerUuid), self.instance.start_timer(timerUuid)) == (True, False, True, False)
        assert (self.instance.reset_timer(timerUuid), self.instance.get_timer(timerUuid).timerState, self.instance.get_running_timers()) == (True, "ready", [])
        assert (self.instance.remove_timer(timerUuid), self.instance.reset_timer(timerUuid)) == (True, False)
        assert self.get_events_names() == ["TimerPaused", "FailedPauseTimer", "TimerStarted", "FailedStartTimer", "TimerResetted", "TimerUnregistered", "TimerNotFound"]

    def test_finish(self):
        timerUuid = self.instance.launch_timer("pasta", 600).uuid
        notificationManager = self.create_notification_manager()
        assert self.instance.finish_timers(notificationManager) == []
        self.finish_time(timerUuid)
        self.receivedEvents.clear()
        assert ([timer.uuid for timer in self.instance.finish_timers(notificationManager)], self.instance.finish_timers(notificationManager)) == ([timerUuid], [])
        assert (self.instance.get_timer(timerUuid).timerState, self.get_events_names()) == ("finished", ["TimerFinished"])
        notification = notificationManager.get_notifications()[0]
        assert (notification.notificationTitle, notification.notificationText, notification.notificationLevel) == (TIMER_FINISHED_TITLE, "pasta", "good")
