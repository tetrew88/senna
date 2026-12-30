"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.domicileMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorComparisonError
    target = DomicileMonitorTarget()