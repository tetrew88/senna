"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.modMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorComparisonError
    target = ModMonitorTarget()
