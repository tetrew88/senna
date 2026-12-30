"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.failedCheckDomicileMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileMonitorDiff
    target = DomicileMonitorTarget()