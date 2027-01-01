"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedChangeMeasureHistoryState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMeasureHistoryState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMeasureHistoryState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMeasureHistoryState
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureHistoryStateError",
        "event": "failed change measure history state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change measure history state error",
        "classDescription": "class contained all basic information/functinality of a failed change measure history state error"
    }
