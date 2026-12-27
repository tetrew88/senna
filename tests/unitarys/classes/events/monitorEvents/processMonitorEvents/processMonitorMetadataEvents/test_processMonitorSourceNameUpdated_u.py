"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorSourceNameUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorSourceNameUpdated, ProcessMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "processMonitorMetadataEvent",
        "event": "process monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor source name updated event"
    }
