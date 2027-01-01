"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistorySourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistorySourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistorySourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistorySourceName
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "measureHistoryMetadataError",
        "event": "failed update measure history source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history source name error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history source name error"
    }
