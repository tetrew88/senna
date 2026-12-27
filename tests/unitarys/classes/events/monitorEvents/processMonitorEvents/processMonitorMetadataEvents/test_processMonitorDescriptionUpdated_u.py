"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorDescriptionUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorDescriptionUpdated, ProcessMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "processMonitorMetadataEvent",
        "event": "process monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor description updated event"
    }
