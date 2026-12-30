"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDetectionStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDetectionStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDetectionStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDetectionStarted
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "startDetection",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device detection started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device detection started event",
        "classDescription": "class contained all basic information/functinality of a home automation device detection started event"
    }
