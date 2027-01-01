"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedUnregisterMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterMeasureMonitor
    target = MeasureMonitorTarget()