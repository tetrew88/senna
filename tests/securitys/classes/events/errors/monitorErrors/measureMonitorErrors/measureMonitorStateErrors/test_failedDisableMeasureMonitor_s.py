"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedDisableMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableMeasureMonitor
    target = MeasureMonitorTarget()