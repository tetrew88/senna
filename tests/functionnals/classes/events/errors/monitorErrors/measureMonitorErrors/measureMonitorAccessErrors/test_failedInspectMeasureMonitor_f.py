"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.failedInspectMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectMeasureMonitor
    target = MeasureMonitorTarget()