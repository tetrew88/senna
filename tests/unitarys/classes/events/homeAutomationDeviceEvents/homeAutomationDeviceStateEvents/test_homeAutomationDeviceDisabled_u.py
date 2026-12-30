"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDisabled
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device disabled event",
        "classDescription": "class contained all basic information/functinality of a home automation device disabled event"
    }
