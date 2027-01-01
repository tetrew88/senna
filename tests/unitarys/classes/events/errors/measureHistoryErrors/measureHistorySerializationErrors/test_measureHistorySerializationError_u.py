"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.measureHistorySerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistorySerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistorySerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistorySerializationError
    target = MeasureHistoryTarget()
    mothers = (ClassSerializationError, MeasureHistoryError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureHistorySerializationError",
        "event": "measure history serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure history serialization error",
        "classDescription": "class contained all basic information/functinality of all measure history serialization error of the core"
    }
