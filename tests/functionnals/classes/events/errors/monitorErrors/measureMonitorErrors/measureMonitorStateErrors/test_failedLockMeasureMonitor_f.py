"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedLockMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockMeasureMonitor
    target = MeasureMonitorTarget()