"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.incompatibleDomicileMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleDomicileMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleDomicileMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleDomicileMonitorComparison
    target = DomicileMonitorTarget()