"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.failedUpdateMeasureMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitorExtraData
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, MeasureMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "measureMonitorMetadataError",
        "event": "failed update measure monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor extra data error"
    }