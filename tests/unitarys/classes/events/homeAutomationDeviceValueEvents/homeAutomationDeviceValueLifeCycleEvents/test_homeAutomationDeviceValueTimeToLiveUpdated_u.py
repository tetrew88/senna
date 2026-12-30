"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTimeToLiveUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationDeviceValueLifeCycleEvent",
        "event": "home automation device value time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value time to live updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value time to live updated event"
    }
