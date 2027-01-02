"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerReadOnlyError
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "timerStateError",
        "event": "timer read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of timer read only error",
        "classDescription": "class contained all basic information/functinality of a timer read only error"
    }
