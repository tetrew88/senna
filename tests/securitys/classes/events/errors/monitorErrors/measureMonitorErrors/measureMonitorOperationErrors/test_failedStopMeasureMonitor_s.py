"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStopMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopMeasureMonitor
    target = MeasureMonitorTarget()