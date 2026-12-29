"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.incompatibleEventMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleEventMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleEventMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleEventMonitorComparison
    target = EventMonitorTarget()
