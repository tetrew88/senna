"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedChangeMeasureMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMeasureMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMeasureMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMeasureMonitorPriority
    target = MeasureMonitorTarget()