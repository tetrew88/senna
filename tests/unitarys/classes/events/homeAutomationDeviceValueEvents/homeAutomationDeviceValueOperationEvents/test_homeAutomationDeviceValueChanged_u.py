"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueChanged
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "change",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationEvent",
        "event": "home automation device value changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device value changed event"
    }
