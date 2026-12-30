"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceLifeCycleEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassLifeCycleEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device life cycle event",
        "classDescription": "class contained all basic information/functinality of a home automation device life cycle event"
    }
