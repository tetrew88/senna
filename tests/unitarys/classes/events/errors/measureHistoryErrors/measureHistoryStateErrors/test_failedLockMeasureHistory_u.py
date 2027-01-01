"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedLockMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateError",
        "event": "failed lock measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock measure history error",
        "classDescription": "class contained all basic information/functinality of a failed lock measure history error"
    }
