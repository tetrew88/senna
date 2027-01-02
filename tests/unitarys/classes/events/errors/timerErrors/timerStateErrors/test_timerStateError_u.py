"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerStateError
    target = TimerTarget()
    mothers = (ClassStateError, TimerError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "timerStateError",
        "event": "timer state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer state error",
        "classDescription": "class contained all basic information/functinality of all timer state error of the core"
    }
