"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.systemMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorComparisonError
    target = SystemMonitorTarget()
