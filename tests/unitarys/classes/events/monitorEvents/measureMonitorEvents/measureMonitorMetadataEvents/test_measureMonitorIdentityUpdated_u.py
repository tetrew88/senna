"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorIdentityUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorIdentityUpdated, MeasureMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "measureMonitorMetadataEvent",
        "event": "measure monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor identity updated event"
    }