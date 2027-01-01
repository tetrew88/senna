"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.measureHistoryExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryExpiredError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "measure history expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of measure history expired error",
        "classDescription": "class contained all basic information/functinality of a measure history expired error"
    }
