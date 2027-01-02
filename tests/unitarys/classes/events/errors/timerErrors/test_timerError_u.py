"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerError
    target = TimerTarget()
    mothers = (TimerEvent, ClassError)
    defaultValues = {
        "eventType": "timerError",
        "event": "timer error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer error",
        "classDescription": "class contained all basic information/functinality of all timer error of the core"
    }
