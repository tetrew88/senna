"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedCloneMeasureMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneMeasureMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneMeasureMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneMeasureMonitor
    target = MeasureMonitorTarget()