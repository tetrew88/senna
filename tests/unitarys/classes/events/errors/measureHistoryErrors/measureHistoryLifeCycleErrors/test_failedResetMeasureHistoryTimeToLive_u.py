"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedResetMeasureHistoryTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetMeasureHistoryTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetMeasureHistoryTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetMeasureHistoryTimeToLive
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "failed reset measure history time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset measure history time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset measure history time to live error"
    }
