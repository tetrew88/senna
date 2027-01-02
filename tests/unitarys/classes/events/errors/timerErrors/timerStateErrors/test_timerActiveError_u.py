"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerActiveError
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "timerStateError",
        "event": "timer active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of timer active error",
        "classDescription": "class contained all basic information/functinality of a timer active error"
    }
