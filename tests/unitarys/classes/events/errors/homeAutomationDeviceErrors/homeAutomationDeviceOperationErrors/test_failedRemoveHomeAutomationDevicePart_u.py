"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.failedRemoveHomeAutomationDevicePart import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHomeAutomationDevicePart_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHomeAutomationDevicePart

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHomeAutomationDevicePart
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationError,)
    defaultValues = {
        "homeAutomationDeviceAction": "removePart",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationError",
        "event": "failed remove home automation device part",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove home automation device part error",
        "classDescription": "class contained all basic information/functinality of a failed remove home automation device part error"
    }
