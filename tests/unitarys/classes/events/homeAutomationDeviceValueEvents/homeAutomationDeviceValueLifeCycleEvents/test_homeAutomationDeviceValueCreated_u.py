"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueCreated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value created event",
        "classDescription": "class contained all basic information/functinality of a home automation device value created event"
    }
