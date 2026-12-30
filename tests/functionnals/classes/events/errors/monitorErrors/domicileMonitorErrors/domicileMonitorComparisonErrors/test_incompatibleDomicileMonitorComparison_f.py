"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.incompatibleDomicileMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleDomicileMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleDomicileMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleDomicileMonitorComparison
    target = DomicileMonitorTarget()