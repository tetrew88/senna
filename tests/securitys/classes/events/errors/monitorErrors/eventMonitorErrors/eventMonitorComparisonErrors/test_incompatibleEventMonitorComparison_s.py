"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.incompatibleEventMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleEventMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleEventMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleEventMonitorComparison
    target = EventMonitorTarget()
