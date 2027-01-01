"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedRegisterMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterMeasureMonitor
    target = MeasureMonitorTarget()