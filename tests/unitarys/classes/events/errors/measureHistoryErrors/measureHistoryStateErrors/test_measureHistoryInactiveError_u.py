"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryInactiveError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateError",
        "event": "measure history inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of measure history inactive error",
        "classDescription": "class contained all basic information/functinality of a measure history inactive error"
    }
