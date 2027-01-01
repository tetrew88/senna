"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryActiveError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateError",
        "event": "measure history active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of measure history active error",
        "classDescription": "class contained all basic information/functinality of a measure history active error"
    }
