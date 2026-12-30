"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueInspected
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationDeviceValueAccessEvent",
        "event": "home automation device value inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value inspected event",
        "classDescription": "class contained all basic information/functinality of a home automation device value inspected event"
    }
