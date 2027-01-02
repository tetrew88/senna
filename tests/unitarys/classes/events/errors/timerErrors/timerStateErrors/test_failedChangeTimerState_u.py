"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedChangeTimerState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeTimerState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeTimerState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeTimerState
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "timerStateError",
        "event": "failed change timer state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change timer state error",
        "classDescription": "class contained all basic information/functinality of a failed change timer state error"
    }
