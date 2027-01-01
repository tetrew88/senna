"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStartMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartMeasureMonitor
    target = MeasureMonitorTarget()