"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.eventMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorComparisonError
    target = EventMonitorTarget()
