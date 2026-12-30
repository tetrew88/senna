"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTagsEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorTagsEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationDeviceMonitorTagsEvent",
        "event": "home automation device monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor tags event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor tags event"
    }
