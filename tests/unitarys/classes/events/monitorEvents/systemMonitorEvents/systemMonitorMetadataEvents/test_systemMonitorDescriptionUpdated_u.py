"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorDescriptionUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorDescriptionUpdated, SystemMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "systemMonitorMetadataEvent",
        "event": "system monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor description updated event"
    }
