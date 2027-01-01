"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryStateError
    target = MeasureHistoryTarget()
    mothers = (ClassStateError, MeasureHistoryError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureHistoryStateError",
        "event": "measure history state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history state error",
        "classDescription": "class contained all basic information/functinality of all measure history state error of the core"
    }
