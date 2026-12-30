"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStorageEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStorageEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationDeviceMonitorStorageEvent",
        "event": "home automation device monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor storage event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor storage event"
    }
