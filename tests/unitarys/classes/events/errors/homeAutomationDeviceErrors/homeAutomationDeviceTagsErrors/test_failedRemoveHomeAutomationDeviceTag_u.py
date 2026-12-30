"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedRemoveHomeAutomationDeviceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHomeAutomationDeviceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHomeAutomationDeviceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHomeAutomationDeviceTag
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "homeAutomationDeviceTagsError",
        "event": "failed remove home automation device tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove home automation device tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove home automation device tag error"
    }
