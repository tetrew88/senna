"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorMetadataEvent
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorMetadataEvent, HomeAutomationDeviceMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMonitorMetadataEvent",
        "event": "home automation device monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor metadata event"
    }
