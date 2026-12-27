"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorSourceNameUpdated
    target = SystemMonitorTarget()
    mothers = (MonitorSourceNameUpdated, SystemMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "systemMonitorMetadataEvent",
        "event": "system monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a system monitor source name updated event"
    }
