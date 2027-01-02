"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerUnlockedError
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateError",
        "event": "timer unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of timer unlocked error",
        "classDescription": "class contained all basic information/functinality of a timer unlocked error"
    }
