"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDetectionEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDetectionEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDetectionEnded
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "endDetection",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device detection ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device detection ended event",
        "classDescription": "class contained all basic information/functinality of a home automation device detection ended event"
    }
