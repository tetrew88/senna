"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.failedCheckDomicileMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileMonitorChecksum
    target = DomicileMonitorTarget()