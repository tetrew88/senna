"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.failedCheckApplicationMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationMonitorChecksum
    target = ApplicationMonitorTarget()
