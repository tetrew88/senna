"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedCloneTimer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneTimer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneTimer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneTimer
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "failed clone timer",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone timer error",
        "classDescription": "class contained all basic information/functinality of a failed clone timer error"
    }
