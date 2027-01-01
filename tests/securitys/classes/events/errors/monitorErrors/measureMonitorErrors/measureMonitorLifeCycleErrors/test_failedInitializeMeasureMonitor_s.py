"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedInitializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeMeasureMonitor
    target = MeasureMonitorTarget()