"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryMetadataErrors.measureHistoryMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryMetadataError
    target = MeasureHistoryTarget()
    mothers = (ClassMetadataError, MeasureHistoryError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "measureHistoryMetadataError",
        "event": "measure history metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure history metadata error",
        "classDescription": "class contained all basic information/functinality of all measure history metadata error of the core"
    }
