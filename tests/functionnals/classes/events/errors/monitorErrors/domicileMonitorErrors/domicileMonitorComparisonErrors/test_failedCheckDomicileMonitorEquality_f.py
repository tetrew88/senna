"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.failedCheckDomicileMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileMonitorEquality
    target = DomicileMonitorTarget()