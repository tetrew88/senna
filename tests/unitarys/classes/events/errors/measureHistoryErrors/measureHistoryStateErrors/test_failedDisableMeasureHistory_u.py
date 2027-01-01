"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedDisableMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateError",
        "event": "failed disable measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable measure history error",
        "classDescription": "class contained all basic information/functinality of a failed disable measure history error"
    }
