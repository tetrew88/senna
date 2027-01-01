"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorExtraDataUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorExtraDataUpdated, MeasureMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "measureMonitorMetadataEvent",
        "event": "measure monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor extra data updated event"
    }