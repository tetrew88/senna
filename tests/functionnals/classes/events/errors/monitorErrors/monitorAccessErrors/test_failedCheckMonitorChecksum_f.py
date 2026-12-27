"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.failedCheckMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMonitorChecksum
    target = MonitorTarget()
