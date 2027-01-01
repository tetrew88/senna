"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitorDescription
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, MeasureMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "measureMonitorMetadataError",
        "event": "failed update measure monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor description error"
    }