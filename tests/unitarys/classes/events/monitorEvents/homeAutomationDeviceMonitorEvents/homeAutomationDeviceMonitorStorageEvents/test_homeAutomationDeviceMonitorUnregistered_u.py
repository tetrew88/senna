"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorUnregistered
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorUnregistered, HomeAutomationDeviceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationDeviceMonitorStorageEvent",
        "event": "home automation device monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor unregistered event"
    }
