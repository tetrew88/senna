"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.incompatibleProcessMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProcessMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProcessMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProcessMonitorComparison
    target = ProcessMonitorTarget()
