"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedStartTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartTimer
    target = TimerTarget()
    mothers = (TimerOperationError,)
    defaultValues = {
        "timerAction": "start",
        "eventType": "timerOperationError",
        "event": "failed start timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start timer error",
        "classDescription": "class contained all basic information/functinality of a failed start timer error"
    }
