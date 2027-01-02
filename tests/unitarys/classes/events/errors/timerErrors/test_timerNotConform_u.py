"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerNotConform
    target = TimerTarget()
    mothers = (ClassNotConform, TimerError)
    defaultValues = {
        "eventType": "timerError",
        "event": "timer not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of timer not conform error",
        "classDescription": "class contained all basic information/functinality of a timer not conform error"
    }
