"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.failedCheckModMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModMonitorEquality
    target = ModMonitorTarget()
