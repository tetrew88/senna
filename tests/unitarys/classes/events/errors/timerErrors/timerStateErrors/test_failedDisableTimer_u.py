"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedDisableTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableTimer
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "timerStateError",
        "event": "failed disable timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable timer error",
        "classDescription": "class contained all basic information/functinality of a failed disable timer error"
    }
