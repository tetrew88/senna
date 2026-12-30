"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueMetadataErrors.homeAutomationDeviceValueMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueMetadataError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassMetadataError, HomeAutomationDeviceValueError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceValueMetadataError",
        "event": "home automation device value metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device value metadata error",
        "classDescription": "class contained all basic information/functinality of all home automation device value metadata error of the core"
    }
