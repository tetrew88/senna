"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorSaved
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorSaved, HomeAutomationDeviceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationDeviceMonitorStorageEvent",
        "event": "home automation device monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor saved event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor saved event"
    }
