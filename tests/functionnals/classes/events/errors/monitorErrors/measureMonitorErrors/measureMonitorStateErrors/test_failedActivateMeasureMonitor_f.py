"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedActivateMeasureMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateMeasureMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateMeasureMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateMeasureMonitor
    target = MeasureMonitorTarget()