"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceHeatingStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceHeatingStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceHeatingStarted
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "startHeating",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device heating started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device heating started event",
        "classDescription": "class contained all basic information/functinality of a home automation device heating started event"
    }
