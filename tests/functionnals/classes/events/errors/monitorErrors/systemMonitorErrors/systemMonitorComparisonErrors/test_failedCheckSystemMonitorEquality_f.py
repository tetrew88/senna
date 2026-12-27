"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.failedCheckSystemMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemMonitorEquality
    target = SystemMonitorTarget()
