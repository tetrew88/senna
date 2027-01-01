"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistoryExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistoryExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistoryExtraData
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "measureHistoryMetadataError",
        "event": "failed update measure history extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history extra data error"
    }
