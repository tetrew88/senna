"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorIdentityUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorIdentityUpdated, SystemMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "systemMonitorMetadataEvent",
        "event": "system monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor identity updated event"
    }
