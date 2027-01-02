"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedInitializeTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeTimer
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "failed initialize timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize timer error",
        "classDescription": "class contained all basic information/functinality of a failed initialize timer error"
    }
