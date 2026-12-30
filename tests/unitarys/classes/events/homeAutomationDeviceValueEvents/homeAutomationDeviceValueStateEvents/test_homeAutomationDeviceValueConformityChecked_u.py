"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueConformityChecked
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value conformity checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device value conformity checked event"
    }
