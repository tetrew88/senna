"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerInactiveError
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateError",
        "event": "timer inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of timer inactive error",
        "classDescription": "class contained all basic information/functinality of a timer inactive error"
    }
