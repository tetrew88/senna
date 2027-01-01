"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitorSourceName
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, MeasureMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "measureMonitorMetadataError",
        "event": "failed update measure monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor source name error"
    }