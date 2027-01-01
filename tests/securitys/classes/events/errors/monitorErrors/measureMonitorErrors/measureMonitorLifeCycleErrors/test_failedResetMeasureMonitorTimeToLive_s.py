"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedResetMeasureMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetMeasureMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetMeasureMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetMeasureMonitorTimeToLive
    target = MeasureMonitorTarget()