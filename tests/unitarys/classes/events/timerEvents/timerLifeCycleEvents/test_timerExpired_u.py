"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerExpired
    target = TimerTarget()
    mothers = (TimerLifeCycleEvent,)
    defaultValues = {
        "eventType": "timerLifeCycleEvent",
        "event": "timer expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer expired event",
        "classDescription": "class contained all basic information/functinality of a timer expired event"
    }
