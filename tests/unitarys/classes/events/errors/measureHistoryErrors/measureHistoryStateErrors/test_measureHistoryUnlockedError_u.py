"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryUnlockedError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateError",
        "event": "measure history unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of measure history unlocked error",
        "classDescription": "class contained all basic information/functinality of a measure history unlocked error"
    }
