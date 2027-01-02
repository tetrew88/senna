"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.timerErrors.timerTagsErrors.failedUpdateTimerTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTimerTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTimerTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTimerTags
    target = TimerTarget()
    mothers = (TimerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "timerTagsError",
        "event": "failed update timer tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update timer tags error",
        "classDescription": "class contained all basic information/functinality of a failed update timer tags error"
    }
