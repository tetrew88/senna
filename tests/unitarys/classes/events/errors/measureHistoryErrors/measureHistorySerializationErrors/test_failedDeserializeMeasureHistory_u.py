"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.failedDeserializeMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistorySerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureHistorySerializationError",
        "event": "failed deserialize measure history",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize measure history error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize measure history error"
    }
