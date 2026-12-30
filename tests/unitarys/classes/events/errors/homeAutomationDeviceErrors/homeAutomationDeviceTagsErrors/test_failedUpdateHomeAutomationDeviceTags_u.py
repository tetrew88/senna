"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedUpdateHomeAutomationDeviceTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceTags
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "homeAutomationDeviceTagsError",
        "event": "failed update home automation device tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device tags error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device tags error"
    }
