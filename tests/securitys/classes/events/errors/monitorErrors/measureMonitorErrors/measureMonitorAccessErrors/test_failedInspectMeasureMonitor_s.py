"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.failedInspectMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectMeasureMonitor
    target = MeasureMonitorTarget()