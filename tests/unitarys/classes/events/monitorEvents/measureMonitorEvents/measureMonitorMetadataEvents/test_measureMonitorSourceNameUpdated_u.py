"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorSourceNameUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorSourceNameUpdated, MeasureMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "measureMonitorMetadataEvent",
        "event": "measure monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor source name updated event"
    }