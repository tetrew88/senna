"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceAccessEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassAccessEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceAccessEvent",
        "event": "home automation device access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device access event",
        "classDescription": "class contained all basic information/functinality of a home automation device access event"
    }
