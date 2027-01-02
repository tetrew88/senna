"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.timerTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerTagsError
    target = TimerTarget()
    mothers = (ClassTagsError, TimerError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "timerTagsError",
        "event": "timer tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of timer tags error",
        "classDescription": "class contained all basic information/functinality of all timer tags error of the core"
    }
