"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerLifeCycleErrors.timerExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerExpiredError
    target = TimerTarget()
    mothers = (TimerLifeCycleError,)
    defaultValues = {
        "eventType": "timerLifeCycleError",
        "event": "timer expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of timer expired error",
        "classDescription": "class contained all basic information/functinality of a timer expired error"
    }
