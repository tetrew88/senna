"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueExpired
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value expired event",
        "classDescription": "class contained all basic information/functinality of a home automation device value expired event"
    }
