"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.timerNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerNotFound
    target = TimerTarget()
    mothers = (TimerOperationError,)
    defaultValues = {
        "timerAction": "search",
        "eventType": "timerOperationError",
        "event": "timer not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of timer not found error",
        "classDescription": "class contained all basic information/functinality of a timer not found error"
    }
