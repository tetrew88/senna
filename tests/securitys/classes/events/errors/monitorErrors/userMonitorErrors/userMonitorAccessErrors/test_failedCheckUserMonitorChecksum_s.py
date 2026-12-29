"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.failedCheckUserMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserMonitorChecksum
    target = UserMonitorTarget()
