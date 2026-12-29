"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.incompatibleApplicationMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleApplicationMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleApplicationMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleApplicationMonitorComparison
    target = ApplicationMonitorTarget()
