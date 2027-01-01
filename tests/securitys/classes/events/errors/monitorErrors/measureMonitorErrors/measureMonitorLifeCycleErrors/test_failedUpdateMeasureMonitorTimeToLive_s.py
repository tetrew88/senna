"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedUpdateMeasureMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureMonitorTimeToLive
    target = MeasureMonitorTarget()