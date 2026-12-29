"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.failedCheckModMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckModMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckModMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckModMonitorChecksum
    target = ModMonitorTarget()
