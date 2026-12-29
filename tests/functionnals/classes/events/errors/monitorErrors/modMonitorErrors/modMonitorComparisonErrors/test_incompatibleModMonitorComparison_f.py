"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.incompatibleModMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleModMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleModMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleModMonitorComparison
    target = ModMonitorTarget()
