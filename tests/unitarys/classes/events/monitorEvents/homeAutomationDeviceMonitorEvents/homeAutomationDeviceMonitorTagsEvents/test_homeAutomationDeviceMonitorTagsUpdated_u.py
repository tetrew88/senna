"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorTagsEvents.homeAutomationDeviceMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTagsUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorTagsUpdated, HomeAutomationDeviceMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "homeAutomationDeviceMonitorTagsEvent",
        "event": "home automation device monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor tags updated event"
    }
