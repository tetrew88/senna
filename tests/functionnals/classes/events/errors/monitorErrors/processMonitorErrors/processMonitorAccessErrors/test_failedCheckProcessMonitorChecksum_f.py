"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.failedCheckProcessMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessMonitorChecksum
    target = ProcessMonitorTarget()
