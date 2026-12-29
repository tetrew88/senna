"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.modMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorComparisonError
    target = ModMonitorTarget()
