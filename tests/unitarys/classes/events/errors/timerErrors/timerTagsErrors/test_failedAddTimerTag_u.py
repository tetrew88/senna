"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedAddTimerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddTimerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddTimerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddTimerTag
    target = TimerTarget()
    mothers = (TimerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "timerTagsError",
        "event": "failed add timer tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add timer tag error",
        "classDescription": "class contained all basic information/functinality of a failed add timer tag error"
    }
