"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedUnlockMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateError",
        "event": "failed unlock measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock measure history error",
        "classDescription": "class contained all basic information/functinality of a failed unlock measure history error"
    }
