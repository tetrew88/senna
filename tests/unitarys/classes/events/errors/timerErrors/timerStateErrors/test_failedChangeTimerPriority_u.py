"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.failedChangeTimerPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeTimerPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeTimerPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeTimerPriority
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "timerStateError",
        "event": "failed change timer priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change timer priority error",
        "classDescription": "class contained all basic information/functinality of a failed change timer priority error"
    }
