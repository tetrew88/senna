"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceEvent",
        "event": "home automation device event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device event",
        "classDescription": "class contained all basic information/functinality of all home automation device event of the core"
    }
