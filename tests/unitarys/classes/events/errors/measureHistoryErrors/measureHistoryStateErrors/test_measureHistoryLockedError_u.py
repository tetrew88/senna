"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryLockedError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateError",
        "event": "measure history locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of measure history locked error",
        "classDescription": "class contained all basic information/functinality of a measure history locked error"
    }
