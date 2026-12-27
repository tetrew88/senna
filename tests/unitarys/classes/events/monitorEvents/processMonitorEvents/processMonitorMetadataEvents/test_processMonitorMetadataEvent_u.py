"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorMetadataEvent
    target = ProcessMonitorTarget()
    mothers = (MonitorMetadataEvent, ProcessMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "processMonitorMetadataEvent",
        "event": "process monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a process monitor metadata event"
    }
