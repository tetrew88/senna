"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.failedCheckSystemMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemMonitorEquality
    target = SystemMonitorTarget()
