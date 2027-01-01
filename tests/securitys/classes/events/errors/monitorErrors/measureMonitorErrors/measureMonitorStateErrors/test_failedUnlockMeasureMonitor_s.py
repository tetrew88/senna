"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedUnlockMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockMeasureMonitor
    target = MeasureMonitorTarget()