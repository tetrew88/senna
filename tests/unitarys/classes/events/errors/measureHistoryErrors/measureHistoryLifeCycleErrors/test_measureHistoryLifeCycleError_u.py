"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.measureHistoryLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryLifeCycleError
    target = MeasureHistoryTarget()
    mothers = (ClassLifeCycleError, MeasureHistoryError)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "measure history life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure history life cycle error",
        "classDescription": "class contained all basic information/functinality of all measure history life cycle error of the core"
    }
