"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedLockMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockMeasureMonitor
    target = MeasureMonitorTarget()