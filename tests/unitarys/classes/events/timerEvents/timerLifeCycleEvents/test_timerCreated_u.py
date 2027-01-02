"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerLifeCycleEvents.timerCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerCreated
    target = TimerTarget()
    mothers = (TimerLifeCycleEvent,)
    defaultValues = {
        "eventType": "timerLifeCycleEvent",
        "event": "timer created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer created event",
        "classDescription": "class contained all basic information/functinality of a timer created event"
    }
