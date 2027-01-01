"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedCleanMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCleanMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCleanMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCleanMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryOperationError,)
    defaultValues = {
        "measureHistoryOperation": "clean",
        "eventType": "measureHistoryOperationError",
        "event": "failed clean measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clean measure history error",
        "classDescription": "class contained all basic information/functinality of a failed clean measure history error"
    }
