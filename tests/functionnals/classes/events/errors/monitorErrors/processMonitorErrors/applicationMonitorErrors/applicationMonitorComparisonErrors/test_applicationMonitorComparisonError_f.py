"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.applicationMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorComparisonError
    target = ApplicationMonitorTarget()
