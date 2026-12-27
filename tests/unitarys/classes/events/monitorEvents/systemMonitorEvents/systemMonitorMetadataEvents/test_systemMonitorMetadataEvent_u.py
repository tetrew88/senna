"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorMetadataEvent
    target = SystemMonitorTarget()
    mothers = (MonitorMetadataEvent, SystemMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemMonitorMetadataEvent",
        "event": "system monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a system monitor metadata event"
    }
