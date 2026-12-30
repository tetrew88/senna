"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.failedUpdateHomeAutomationDeviceValueTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceValueTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceValueTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceValueTags
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "homeAutomationDeviceValueTagsError",
        "event": "failed update home automation device value tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device value tags error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device value tags error"
    }
