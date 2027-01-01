"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedUpdateMeasureMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitorTimeToLive
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, MeasureMonitorLifeCycleError)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleError",
        "event": "failed update measure monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor time to live error"
    }