"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.measureMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorMetadataError
    target = MeasureMonitorTarget()
    mothers = (MonitorMetadataError, MeasureMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "measureMonitorMetadataError",
        "event": "measure monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a measure monitor metadata error"
    }