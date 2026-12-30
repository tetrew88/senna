"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueRequested_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueRequested

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueRequested
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "request",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationEvent",
        "event": "home automation device value requested",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value requested event",
        "classDescription": "class contained all basic information/functinality of a home automation device value requested event"
    }
