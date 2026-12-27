"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.failedCheckMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMonitorEquality
    target = MonitorTarget()
