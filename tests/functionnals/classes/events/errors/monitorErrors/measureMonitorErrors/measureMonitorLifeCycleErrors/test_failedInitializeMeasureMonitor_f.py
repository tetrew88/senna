"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedInitializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeMeasureMonitor
    target = MeasureMonitorTarget()