"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceActivated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device activated event",
        "classDescription": "class contained all basic information/functinality of a home automation device activated event"
    }
