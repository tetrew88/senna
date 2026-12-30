"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceMetadataErrors.homeAutomationDeviceMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMetadataError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassMetadataError, HomeAutomationDeviceError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMetadataError",
        "event": "home automation device metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device metadata error",
        "classDescription": "class contained all basic information/functinality of all home automation device metadata error of the core"
    }
