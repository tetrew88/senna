"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTimeToLiveResetted
    target = TimerTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (TimerTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "timerLifeCycleEvent",
        "event": "timer time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a timer time to live resetted event"
    }
