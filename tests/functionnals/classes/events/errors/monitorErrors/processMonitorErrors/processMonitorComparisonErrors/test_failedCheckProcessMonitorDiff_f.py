"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.failedCheckProcessMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessMonitorDiff
    target = ProcessMonitorTarget()
