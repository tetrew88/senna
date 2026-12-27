"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorIdentityUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorIdentityUpdated, ProcessMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "processMonitorMetadataEvent",
        "event": "process monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor identity updated event"
    }
