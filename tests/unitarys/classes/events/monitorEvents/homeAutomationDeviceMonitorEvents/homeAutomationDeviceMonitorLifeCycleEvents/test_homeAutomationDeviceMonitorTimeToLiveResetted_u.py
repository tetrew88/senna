"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTimeToLiveResetted
    target = HomeAutomationDeviceMonitorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MonitorTimeToLiveResetted, HomeAutomationDeviceMonitorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor time to live resetted event"
    }
