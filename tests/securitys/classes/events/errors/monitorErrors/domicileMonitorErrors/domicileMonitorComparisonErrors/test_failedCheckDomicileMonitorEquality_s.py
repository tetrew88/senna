"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.failedCheckDomicileMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileMonitorEquality
    target = DomicileMonitorTarget()