"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceInspected
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationDeviceAccessEvent",
        "event": "home automation device inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device inspected event",
        "classDescription": "class contained all basic information/functinality of a home automation device inspected event"
    }
