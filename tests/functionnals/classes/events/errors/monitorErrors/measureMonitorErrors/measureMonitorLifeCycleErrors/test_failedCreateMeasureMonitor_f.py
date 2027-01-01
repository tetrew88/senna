"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.failedCreateMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateMeasureMonitor
    target = MeasureMonitorTarget()