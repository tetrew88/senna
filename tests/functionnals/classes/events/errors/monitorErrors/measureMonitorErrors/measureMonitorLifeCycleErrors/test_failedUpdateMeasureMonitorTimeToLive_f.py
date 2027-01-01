"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedUpdateMeasureMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureMonitorTimeToLive
    target = MeasureMonitorTarget()