"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.failedChangeMeasureMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMeasureMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMeasureMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMeasureMonitorPriority
    target = MeasureMonitorTarget()