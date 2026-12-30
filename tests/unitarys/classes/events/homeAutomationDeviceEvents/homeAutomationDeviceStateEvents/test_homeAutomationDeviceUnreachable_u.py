"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnreachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceUnreachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceUnreachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceUnreachable
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateEvent,)
    defaultValues = {
        "stateName": "homeAutomationDeviceIsReachable",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device unreachable",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of home automation device unreachable event",
        "classDescription": "class contained all basic information/functinality of a home automation device unreachable event"
    }
