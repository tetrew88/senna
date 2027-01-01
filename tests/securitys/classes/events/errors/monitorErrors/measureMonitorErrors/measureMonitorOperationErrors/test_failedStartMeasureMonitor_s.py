"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStartMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartMeasureMonitor
    target = MeasureMonitorTarget()