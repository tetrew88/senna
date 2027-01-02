"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTimeToLiveUpdated
    target = TimerTarget()
    mothers = (TimerLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "timerLifeCycleEvent",
        "event": "timer time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer time to live updated event",
        "classDescription": "class contained all basic information/functinality of a timer time to live updated event"
    }
