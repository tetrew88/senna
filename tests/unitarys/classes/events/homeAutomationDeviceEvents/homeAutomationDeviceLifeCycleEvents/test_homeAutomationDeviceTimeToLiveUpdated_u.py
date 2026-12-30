"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTimeToLiveUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationDeviceLifeCycleEvent",
        "event": "home automation device time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device time to live updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device time to live updated event"
    }
