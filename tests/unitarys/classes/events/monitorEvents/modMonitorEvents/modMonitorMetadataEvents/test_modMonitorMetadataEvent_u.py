"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorMetadataEvent
    target = ModMonitorTarget()
    mothers = (MonitorMetadataEvent, ModMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "modMonitorMetadataEvent",
        "event": "mod monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a mod monitor metadata event"
    }
