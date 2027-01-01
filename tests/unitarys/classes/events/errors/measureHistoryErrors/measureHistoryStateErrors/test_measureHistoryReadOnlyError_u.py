"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.measureHistoryReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryReadOnlyError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureHistoryStateError",
        "event": "measure history read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of measure history read only error",
        "classDescription": "class contained all basic information/functinality of a measure history read only error"
    }
