"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueDisabled
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value disabled event",
        "classDescription": "class contained all basic information/functinality of a home automation device value disabled event"
    }
