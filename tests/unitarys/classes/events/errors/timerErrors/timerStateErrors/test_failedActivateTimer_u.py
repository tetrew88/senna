"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedActivateTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateTimer
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "timerStateError",
        "event": "failed activate timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate timer error",
        "classDescription": "class contained all basic information/functinality of a failed activate timer error"
    }
