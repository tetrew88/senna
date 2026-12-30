"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceCreated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device created event",
        "classDescription": "class contained all basic information/functinality of a home automation device created event"
    }
