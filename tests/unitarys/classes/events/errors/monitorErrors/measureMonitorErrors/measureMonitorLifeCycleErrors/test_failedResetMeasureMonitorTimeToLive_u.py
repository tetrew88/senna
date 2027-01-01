"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedResetMeasureMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetMeasureMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetMeasureMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetMeasureMonitorTimeToLive
    target = MeasureMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "failed reset measure monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset measure monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset measure monitor time to live error"
    }