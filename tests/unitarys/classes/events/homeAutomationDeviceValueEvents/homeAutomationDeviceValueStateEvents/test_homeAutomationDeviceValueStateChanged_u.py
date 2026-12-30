"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueStateChanged
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value state changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device value state changed event"
    }
