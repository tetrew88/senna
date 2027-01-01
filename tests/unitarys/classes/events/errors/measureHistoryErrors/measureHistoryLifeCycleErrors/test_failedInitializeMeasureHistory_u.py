"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedInitializeMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "failed initialize measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize measure history error",
        "classDescription": "class contained all basic information/functinality of a failed initialize measure history error"
    }
