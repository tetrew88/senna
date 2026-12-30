"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorLifeCycleEvents.homeAutomationDeviceMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = HomeAutomationDeviceMonitorCloned
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorCloned, HomeAutomationDeviceMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "homeAutomationDeviceMonitorLifeCycleEvent",
        "event": "home automation device monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor cloned event"
    }
