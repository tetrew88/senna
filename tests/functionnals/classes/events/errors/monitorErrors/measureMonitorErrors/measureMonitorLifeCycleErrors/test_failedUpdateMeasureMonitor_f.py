"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedUpdateMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMeasureMonitor
    target = MeasureMonitorTarget()