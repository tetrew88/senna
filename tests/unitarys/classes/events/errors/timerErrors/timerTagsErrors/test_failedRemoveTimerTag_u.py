"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedRemoveTimerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveTimerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveTimerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveTimerTag
    target = TimerTarget()
    mothers = (TimerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "timerTagsError",
        "event": "failed remove timer tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove timer tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove timer tag error"
    }
