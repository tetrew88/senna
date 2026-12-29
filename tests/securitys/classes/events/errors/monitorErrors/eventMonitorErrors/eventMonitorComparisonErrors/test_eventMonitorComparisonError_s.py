"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.eventMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorComparisonError
    target = EventMonitorTarget()
