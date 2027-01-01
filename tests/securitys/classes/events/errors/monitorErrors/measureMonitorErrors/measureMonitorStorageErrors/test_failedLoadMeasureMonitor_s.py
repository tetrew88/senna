"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedLoadMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadMeasureMonitor
    target = MeasureMonitorTarget()