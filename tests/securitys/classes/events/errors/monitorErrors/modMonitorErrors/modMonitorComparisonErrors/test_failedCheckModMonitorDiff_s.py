"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.failedCheckModMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModMonitorDiff
    target = ModMonitorTarget()
