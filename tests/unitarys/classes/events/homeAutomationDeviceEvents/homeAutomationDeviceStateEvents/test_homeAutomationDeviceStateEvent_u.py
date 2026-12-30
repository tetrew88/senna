"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceStateEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassStateEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device state event",
        "classDescription": "class contained all basic information/functinality of a home automation device state event"
    }
