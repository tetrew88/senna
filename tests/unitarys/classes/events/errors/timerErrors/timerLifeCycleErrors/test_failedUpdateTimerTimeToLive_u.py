"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedUpdateTimerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimerTimeToLive
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "failed update timer time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update timer time to live error"
    }
