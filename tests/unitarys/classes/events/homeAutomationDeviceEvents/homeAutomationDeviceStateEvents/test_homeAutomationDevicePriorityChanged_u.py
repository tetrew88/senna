"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDevicePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDevicePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDevicePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDevicePriorityChanged
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device priority changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device priority changed event"
    }
