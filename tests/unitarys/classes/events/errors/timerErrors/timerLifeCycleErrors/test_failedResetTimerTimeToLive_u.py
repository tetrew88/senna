"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.failedResetTimerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetTimerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetTimerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetTimerTimeToLive
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "failed reset timer time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset timer time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset timer time to live error"
    }
