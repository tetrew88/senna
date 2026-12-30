"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.failedAddHomeAutomationDeviceValueTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHomeAutomationDeviceValueTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHomeAutomationDeviceValueTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHomeAutomationDeviceValueTag
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "homeAutomationDeviceValueTagsError",
        "event": "failed add home automation device value tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add home automation device value tag error",
        "classDescription": "class contained all basic information/functinality of a failed add home automation device value tag error"
    }
