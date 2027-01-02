"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerUpdated
    target = TimerTarget()
    mothers = (TimerLifeCycleEvent,)
    defaultValues = {
        "eventType": "timerLifeCycleEvent",
        "event": "timer updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer updated event",
        "classDescription": "class contained all basic information/functinality of a timer updated event"
    }
