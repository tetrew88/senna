"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryLifeCycleErrors.failedUpdateMeasureHistoryTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistoryTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistoryTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistoryTimeToLive
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleError,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleError",
        "event": "failed update measure history time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history time to live error"
    }
