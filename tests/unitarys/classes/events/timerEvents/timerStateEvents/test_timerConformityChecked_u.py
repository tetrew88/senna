"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerStateEvents.timerConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerConformityChecked
    target = TimerTarget()
    mothers = (TimerStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateEvent",
        "event": "timer conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer conformity checked event",
        "classDescription": "class contained all basic information/functinality of a timer conformity checked event"
    }
