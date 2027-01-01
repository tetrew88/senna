"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceHeatingEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceHeatingEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceHeatingEnded
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "endHeating",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device heating ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device heating ended event",
        "classDescription": "class contained all basic information/functinality of a home automation device heating ended event"
    }
