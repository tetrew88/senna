"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedUpdateMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "failed update measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history error"
    }
