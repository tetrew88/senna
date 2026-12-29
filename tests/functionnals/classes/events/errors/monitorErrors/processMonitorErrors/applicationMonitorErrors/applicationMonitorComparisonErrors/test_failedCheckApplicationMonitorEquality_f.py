"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.failedCheckApplicationMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationMonitorEquality
    target = ApplicationMonitorTarget()
