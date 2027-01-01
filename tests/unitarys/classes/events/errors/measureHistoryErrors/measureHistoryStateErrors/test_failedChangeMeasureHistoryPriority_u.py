"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedChangeMeasureHistoryPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeMeasureHistoryPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeMeasureHistoryPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeMeasureHistoryPriority
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "measureHistoryStateError",
        "event": "failed change measure history priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change measure history priority error",
        "classDescription": "class contained all basic information/functinality of a failed change measure history priority error"
    }
