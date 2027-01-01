"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedDisableMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableMeasureMonitor
    target = MeasureMonitorTarget()