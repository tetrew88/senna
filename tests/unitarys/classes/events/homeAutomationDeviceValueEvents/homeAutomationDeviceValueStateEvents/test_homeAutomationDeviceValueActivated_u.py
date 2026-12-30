"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueActivated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value activated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value activated event"
    }
