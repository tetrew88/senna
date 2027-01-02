"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedLockTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockTimer
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateError",
        "event": "failed lock timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock timer error",
        "classDescription": "class contained all basic information/functinality of a failed lock timer error"
    }
