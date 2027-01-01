"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedCreateMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateMeasureMonitor
    target = MeasureMonitorTarget()