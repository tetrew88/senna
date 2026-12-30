"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceInitialized
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device initialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device initialized event"
    }
