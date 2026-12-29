"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.failedCheckModMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModMonitorEquality
    target = ModMonitorTarget()
