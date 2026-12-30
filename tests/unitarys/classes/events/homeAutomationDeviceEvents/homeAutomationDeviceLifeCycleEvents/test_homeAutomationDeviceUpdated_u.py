"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device updated event"
    }
