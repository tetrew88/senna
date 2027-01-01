"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedCheckMeasures import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMeasures_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMeasures

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMeasures
    target = MeasureMonitorTarget()