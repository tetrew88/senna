"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.failedUpdateMeasureHistoryIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistoryIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistoryIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistoryIdentity
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "measureHistoryMetadataError",
        "event": "failed update measure history identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history identity error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history identity error"
    }
