"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.failedCheckDomicileMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileMonitorDiff
    target = DomicileMonitorTarget()