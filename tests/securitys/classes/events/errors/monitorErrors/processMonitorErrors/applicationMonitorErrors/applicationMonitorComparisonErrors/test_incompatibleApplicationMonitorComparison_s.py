"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.incompatibleApplicationMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleApplicationMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleApplicationMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleApplicationMonitorComparison
    target = ApplicationMonitorTarget()
