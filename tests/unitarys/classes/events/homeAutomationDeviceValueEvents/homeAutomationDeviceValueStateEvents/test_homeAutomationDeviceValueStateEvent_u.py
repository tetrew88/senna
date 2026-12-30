"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueStateEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassStateEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value state event",
        "classDescription": "class contained all basic information/functinality of a home automation device value state event"
    }
