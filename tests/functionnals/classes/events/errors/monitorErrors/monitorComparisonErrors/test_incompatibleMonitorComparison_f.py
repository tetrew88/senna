"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.incompatibleMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleMonitorComparison
    target = MonitorTarget()
