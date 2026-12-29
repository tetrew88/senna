"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.failedCheckModMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModMonitorDiff
    target = ModMonitorTarget()
