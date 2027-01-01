"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedActivateMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateMeasureMonitor
    target = MeasureMonitorTarget()