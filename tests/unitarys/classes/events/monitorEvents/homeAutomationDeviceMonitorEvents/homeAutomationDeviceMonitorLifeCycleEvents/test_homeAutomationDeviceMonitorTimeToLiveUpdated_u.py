"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTimeToLiveUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorTimeToLiveUpdated, HomeAutomationDeviceMonitorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor time to live updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor time to live updated event"
    }
