"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedUnlockMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockMeasureMonitor
    target = MeasureMonitorTarget()