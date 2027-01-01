"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorComparisonErrors.measureMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorComparisonError
    target = MeasureMonitorTarget()