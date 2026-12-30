"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.failedAddHomeAutomationDeviceTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHomeAutomationDeviceTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHomeAutomationDeviceTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHomeAutomationDeviceTag
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "homeAutomationDeviceTagsError",
        "event": "failed add home automation device tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add home automation device tag error",
        "classDescription": "class contained all basic information/functinality of a failed add home automation device tag error"
    }
