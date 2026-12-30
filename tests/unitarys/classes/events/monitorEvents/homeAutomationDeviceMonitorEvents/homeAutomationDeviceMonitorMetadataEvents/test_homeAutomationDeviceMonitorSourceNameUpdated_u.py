"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorSourceNameUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorSourceNameUpdated, HomeAutomationDeviceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "homeAutomationDeviceMonitorMetadataEvent",
        "event": "home automation device monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor source name updated event"
    }
