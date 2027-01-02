"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedResetTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetTimer
    target = TimerTarget()
    mothers = (TimerOperationError,)
    defaultValues = {
        "timerAction": "reset",
        "eventType": "timerOperationError",
        "event": "failed reset timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset timer error",
        "classDescription": "class contained all basic information/functinality of a failed reset timer error"
    }
