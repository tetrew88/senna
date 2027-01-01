"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedSaveMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveMeasureMonitor
    target = MeasureMonitorTarget()