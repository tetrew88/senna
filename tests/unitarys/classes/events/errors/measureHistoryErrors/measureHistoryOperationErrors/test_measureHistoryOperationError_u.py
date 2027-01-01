"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryOperationError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryOperationEvent, MeasureHistoryError)
    defaultValues = {
        "measureHistoryOperation": "",
        "eventType": "measureHistoryOperationError",
        "event": "measure history operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history operation error",
        "classDescription": "class contained all basic information/functinality of all measure history operation error of the core"
    }
