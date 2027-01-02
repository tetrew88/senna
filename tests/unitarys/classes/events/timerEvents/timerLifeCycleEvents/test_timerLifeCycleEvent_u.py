"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerLifeCycleEvent
    target = TimerTarget()
    mothers = (ClassLifeCycleEvent, TimerEvent)
    defaultValues = {
        "eventType": "timerLifeCycleEvent",
        "event": "timer life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer life cycle event",
        "classDescription": "class contained all basic information/functinality of a timer life cycle event"
    }
