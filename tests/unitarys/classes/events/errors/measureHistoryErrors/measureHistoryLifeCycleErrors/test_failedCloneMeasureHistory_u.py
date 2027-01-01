"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedCloneMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "failed clone measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone measure history error",
        "classDescription": "class contained all basic information/functinality of a failed clone measure history error"
    }
