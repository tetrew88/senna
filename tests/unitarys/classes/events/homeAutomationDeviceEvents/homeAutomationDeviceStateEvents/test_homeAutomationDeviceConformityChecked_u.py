"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceConformityChecked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device conformity checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device conformity checked event"
    }
