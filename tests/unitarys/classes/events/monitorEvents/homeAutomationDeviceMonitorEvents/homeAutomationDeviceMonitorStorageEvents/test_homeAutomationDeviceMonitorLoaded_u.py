"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorLoaded
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorLoaded, HomeAutomationDeviceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "homeAutomationDeviceMonitorStorageEvent",
        "event": "home automation device monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor loaded event"
    }
