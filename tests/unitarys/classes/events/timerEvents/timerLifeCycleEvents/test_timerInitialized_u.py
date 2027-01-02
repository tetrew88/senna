"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerInitialized
    target = TimerTarget()
    mothers = (TimerLifeCycleEvent,)
    defaultValues = {
        "eventType": "timerLifeCycleEvent",
        "event": "timer initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer initialized event",
        "classDescription": "class contained all basic information/functinality of a timer initialized event"
    }
