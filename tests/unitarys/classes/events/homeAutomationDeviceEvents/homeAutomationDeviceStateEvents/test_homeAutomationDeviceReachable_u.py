"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceReachable
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateEvent,)
    defaultValues = {
        "stateName": "homeAutomationDeviceIsReachable",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device reachable",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device reachable event",
        "classDescription": "class contained all basic information/functinality of a home automation device reachable event"
    }
