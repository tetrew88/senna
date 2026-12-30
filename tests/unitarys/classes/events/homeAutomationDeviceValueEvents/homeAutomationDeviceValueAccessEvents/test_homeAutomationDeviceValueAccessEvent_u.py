"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueAccessEvents.homeAutomationDeviceValueAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueAccessEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassAccessEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceValueAccessEvent",
        "event": "home automation device value access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value access event",
        "classDescription": "class contained all basic information/functinality of a home automation device value access event"
    }
