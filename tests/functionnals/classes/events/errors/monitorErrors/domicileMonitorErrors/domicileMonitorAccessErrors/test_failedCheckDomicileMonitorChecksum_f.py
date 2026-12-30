"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.failedCheckDomicileMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileMonitorChecksum
    target = DomicileMonitorTarget()