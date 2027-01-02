"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerStateErrors.timerPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerPriorityError
    target = TimerTarget()
    mothers = (TimerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "timerStateError",
        "event": "timer priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of timer priority error",
        "classDescription": "class contained all basic information/functinality of a timer priority error"
    }
