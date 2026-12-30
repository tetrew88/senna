"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueTagsErrors.homeAutomationDeviceValueTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTagsError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassTagsError, HomeAutomationDeviceValueError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationDeviceValueTagsError",
        "event": "home automation device value tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device value tags error",
        "classDescription": "class contained all basic information/functinality of all home automation device value tags error of the core"
    }
