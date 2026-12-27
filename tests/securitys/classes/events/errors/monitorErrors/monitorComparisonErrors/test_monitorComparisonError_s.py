"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.monitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorComparisonError
    target = MonitorTarget()
