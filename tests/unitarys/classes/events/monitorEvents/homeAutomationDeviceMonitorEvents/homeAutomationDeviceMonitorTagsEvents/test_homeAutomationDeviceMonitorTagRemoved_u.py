"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTagRemoved
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorTagRemoved, HomeAutomationDeviceMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "homeAutomationDeviceMonitorTagsEvent",
        "event": "home automation device monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor tag removed event"
    }
