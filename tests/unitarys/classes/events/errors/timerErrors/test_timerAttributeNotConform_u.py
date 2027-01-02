"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerAttributeNotConform
    target = TimerTarget()
    mothers = (ClassAttributeNotConform, TimerError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "timerError",
        "event": "timer attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of timer attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a timer attribute not conform error"
    }
