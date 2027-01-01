"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedResetMeasureMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetMeasureMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetMeasureMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetMeasureMonitorTimeToLive
    target = MeasureMonitorTarget()