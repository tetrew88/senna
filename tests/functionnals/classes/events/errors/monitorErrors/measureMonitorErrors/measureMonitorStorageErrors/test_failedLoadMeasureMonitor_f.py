"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedLoadMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadMeasureMonitor
    target = MeasureMonitorTarget()