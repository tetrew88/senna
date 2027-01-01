"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryNotFound
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryOperationError,)
    defaultValues = {
        "measureHistoryOperation": "search",
        "eventType": "measureHistoryOperationError",
        "event": "measure history not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of measure history not found error",
        "classDescription": "class contained all basic information/functinality of a measure history not found error"
    }
