"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.failedCheckMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMonitorDiff
    target = MonitorTarget()
