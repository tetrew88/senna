"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorExtraDataUpdated
    target = ProcessMonitorTarget()
    mothers = (MonitorExtraDataUpdated, ProcessMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "processMonitorMetadataEvent",
        "event": "process monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a process monitor extra data updated event"
    }
