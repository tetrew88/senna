"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorMetadataEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorMetadataEvent, MeasureMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "measureMonitorMetadataEvent",
        "event": "measure monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a measure monitor metadata event"
    }