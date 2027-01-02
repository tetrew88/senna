"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.failedPauseTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedPauseTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedPauseTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedPauseTimer
    target = TimerTarget()
    mothers = (TimerOperationError,)
    defaultValues = {
        "timerAction": "pause",
        "eventType": "timerOperationError",
        "event": "failed pause timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed pause timer error",
        "classDescription": "class contained all basic information/functinality of a failed pause timer error"
    }
