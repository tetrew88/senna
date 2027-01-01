"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistoryDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistoryDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistoryDescription
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "measureHistoryMetadataError",
        "event": "failed update measure history description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history description error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history description error"
    }
