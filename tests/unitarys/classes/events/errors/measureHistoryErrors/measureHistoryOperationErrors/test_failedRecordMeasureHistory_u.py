"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedRecordMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRecordMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRecordMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRecordMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryOperationError,)
    defaultValues = {
        "measureHistoryOperation": "record",
        "eventType": "measureHistoryOperationError",
        "event": "failed record measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed record measure history error",
        "classDescription": "class contained all basic information/functinality of a failed record measure history error"
    }
