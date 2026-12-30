"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceStateChanged
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device state changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device state changed event"
    }
