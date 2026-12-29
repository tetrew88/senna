"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.applicationMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorComparisonError
    target = ApplicationMonitorTarget()
