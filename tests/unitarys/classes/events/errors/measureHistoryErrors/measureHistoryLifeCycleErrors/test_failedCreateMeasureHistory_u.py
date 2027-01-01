"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedCreateMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "failed create measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create measure history error",
        "classDescription": "class contained all basic information/functinality of a failed create measure history error"
    }
