"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryPriorityError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "measureHistoryStateError",
        "event": "measure history priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of measure history priority error",
        "classDescription": "class contained all basic information/functinality of a measure history priority error"
    }
