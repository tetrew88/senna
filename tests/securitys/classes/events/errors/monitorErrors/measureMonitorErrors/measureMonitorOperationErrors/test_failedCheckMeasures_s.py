"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedCheckMeasures import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMeasures_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMeasures

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMeasures
    target = MeasureMonitorTarget()