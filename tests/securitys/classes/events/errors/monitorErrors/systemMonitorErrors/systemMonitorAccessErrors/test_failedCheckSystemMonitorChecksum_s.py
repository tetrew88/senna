"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.failedCheckSystemMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemMonitorChecksum
    target = SystemMonitorTarget()
