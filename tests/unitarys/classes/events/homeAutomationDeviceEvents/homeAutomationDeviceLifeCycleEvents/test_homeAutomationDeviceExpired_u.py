"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceExpired
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device expired event",
        "classDescription": "class contained all basic information/functinality of a home automation device expired event"
    }
