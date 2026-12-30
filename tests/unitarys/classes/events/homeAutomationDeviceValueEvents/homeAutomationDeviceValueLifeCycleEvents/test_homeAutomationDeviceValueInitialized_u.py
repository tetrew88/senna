"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueInitialized
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value initialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device value initialized event"
    }
