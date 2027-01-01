"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedSaveMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveMeasureMonitor
    target = MeasureMonitorTarget()