"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.incompatibleSystemMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSystemMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSystemMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSystemMonitorComparison
    target = SystemMonitorTarget()
