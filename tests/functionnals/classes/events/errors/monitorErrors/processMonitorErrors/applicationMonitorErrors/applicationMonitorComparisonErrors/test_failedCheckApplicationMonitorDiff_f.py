"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.failedCheckApplicationMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationMonitorDiff
    target = ApplicationMonitorTarget()
