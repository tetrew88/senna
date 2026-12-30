"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStorageEvents.homeAutomationDeviceMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorRegistered
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorRegistered, HomeAutomationDeviceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationDeviceMonitorStorageEvent",
        "event": "home automation device monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor registered event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor registered event"
    }
