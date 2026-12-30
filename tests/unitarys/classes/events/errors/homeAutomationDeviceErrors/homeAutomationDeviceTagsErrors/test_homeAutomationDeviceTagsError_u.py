"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceTagsErrors.homeAutomationDeviceTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTagsError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassTagsError, HomeAutomationDeviceError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationDeviceTagsError",
        "event": "home automation device tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device tags error",
        "classDescription": "class contained all basic information/functinality of all home automation device tags error of the core"
    }
