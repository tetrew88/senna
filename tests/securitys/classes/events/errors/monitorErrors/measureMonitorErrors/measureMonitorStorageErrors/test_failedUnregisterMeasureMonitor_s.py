"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedUnregisterMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterMeasureMonitor
    target = MeasureMonitorTarget()