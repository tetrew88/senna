"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedAddHomeAutomationDevicePart import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHomeAutomationDevicePart_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHomeAutomationDevicePart

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHomeAutomationDevicePart
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "addPart",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "failed add home automation device part",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add home automation device part error",
        "classDescription": "class contained all basic information/functinality of a failed add home automation device part error"
    }
