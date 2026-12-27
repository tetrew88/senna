"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.failedCheckProcessMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessMonitorChecksum
    target = ProcessMonitorTarget()
