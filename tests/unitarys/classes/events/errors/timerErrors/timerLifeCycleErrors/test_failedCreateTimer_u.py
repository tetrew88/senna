"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedCreateTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateTimer
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "failed create timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create timer error",
        "classDescription": "class contained all basic information/functinality of a failed create timer error"
    }
