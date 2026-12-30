"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.domicileMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorComparisonError
    target = DomicileMonitorTarget()