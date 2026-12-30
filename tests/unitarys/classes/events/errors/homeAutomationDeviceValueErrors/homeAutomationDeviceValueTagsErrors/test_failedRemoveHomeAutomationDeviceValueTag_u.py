"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.failedRemoveHomeAutomationDeviceValueTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHomeAutomationDeviceValueTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHomeAutomationDeviceValueTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHomeAutomationDeviceValueTag
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "homeAutomationDeviceValueTagsError",
        "event": "failed remove home automation device value tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove home automation device value tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove home automation device value tag error"
    }
