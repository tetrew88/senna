"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueLifeCycleEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassLifeCycleEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value life cycle event",
        "classDescription": "class contained all basic information/functinality of a home automation device value life cycle event"
    }
