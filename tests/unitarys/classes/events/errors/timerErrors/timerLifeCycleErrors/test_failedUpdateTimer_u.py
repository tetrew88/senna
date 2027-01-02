"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimer
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "failed update timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer error",
        "classDescription": "class contained all basic information/functinality of a failed update timer error"
    }
