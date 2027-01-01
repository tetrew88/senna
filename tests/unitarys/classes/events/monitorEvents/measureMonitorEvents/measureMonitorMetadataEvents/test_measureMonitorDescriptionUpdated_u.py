"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorDescriptionUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorDescriptionUpdated, MeasureMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "measureMonitorMetadataEvent",
        "event": "measure monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor description updated event"
    }