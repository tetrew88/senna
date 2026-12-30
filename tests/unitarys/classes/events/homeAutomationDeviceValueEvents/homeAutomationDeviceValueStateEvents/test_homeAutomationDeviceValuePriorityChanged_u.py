"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValuePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValuePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValuePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValuePriorityChanged
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value priority changed event",
        "classDescription": "class contained all basic information/functinality of a home automation device value priority changed event"
    }
