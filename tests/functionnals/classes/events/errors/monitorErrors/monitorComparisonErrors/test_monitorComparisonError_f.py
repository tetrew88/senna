"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.monitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorComparisonError
    target = MonitorTarget()
