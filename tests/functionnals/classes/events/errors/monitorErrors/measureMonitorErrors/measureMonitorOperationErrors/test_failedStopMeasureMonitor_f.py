"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStopMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopMeasureMonitor
    target = MeasureMonitorTarget()