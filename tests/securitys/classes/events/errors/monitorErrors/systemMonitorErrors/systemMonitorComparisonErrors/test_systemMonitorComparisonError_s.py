"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.systemMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorComparisonError
    target = SystemMonitorTarget()
