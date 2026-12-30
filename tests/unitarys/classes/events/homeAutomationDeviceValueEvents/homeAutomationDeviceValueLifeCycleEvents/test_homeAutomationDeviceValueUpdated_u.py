"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value updated event"
    }
