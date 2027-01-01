"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedActivateMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateError",
        "event": "failed activate measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate measure history error",
        "classDescription": "class contained all basic information/functinality of a failed activate measure history error"
    }
