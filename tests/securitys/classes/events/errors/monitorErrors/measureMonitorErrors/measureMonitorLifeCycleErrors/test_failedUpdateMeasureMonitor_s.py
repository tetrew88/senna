"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedUpdateMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMeasureMonitor
    target = MeasureMonitorTarget()