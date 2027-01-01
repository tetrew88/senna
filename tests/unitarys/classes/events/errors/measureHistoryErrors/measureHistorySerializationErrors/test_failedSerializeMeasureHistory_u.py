"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistorySerializationErrors.failedSerializeMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistorySerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureHistorySerializationError",
        "event": "failed serialize measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize measure history error",
        "classDescription": "class contained all basic information/functinality of a failed serialize measure history error"
    }
