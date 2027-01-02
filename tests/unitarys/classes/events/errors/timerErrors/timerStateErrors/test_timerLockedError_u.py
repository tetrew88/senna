"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerLockedError
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "timerStateError",
        "event": "timer locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of timer locked error",
        "classDescription": "class contained all basic information/functinality of a timer locked error"
    }
