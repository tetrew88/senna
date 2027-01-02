"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerOperationErrors.timerOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerOperationError
    target = TimerTarget()
    mothers = (TimerOperationEvent, TimerError)
    defaultValues = {
        "timerAction": "",
        "eventType": "timerOperationError",
        "event": "timer operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer operation error",
        "classDescription": "class contained all basic information/functinality of all timer operation error of the core"
    }
