"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTagAdded
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorTagAdded, HomeAutomationDeviceMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "homeAutomationDeviceMonitorTagsEvent",
        "event": "home automation device monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor tag added event"
    }
