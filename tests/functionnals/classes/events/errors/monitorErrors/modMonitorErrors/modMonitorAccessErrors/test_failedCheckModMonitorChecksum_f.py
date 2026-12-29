"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.failedCheckModMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModMonitorChecksum
    target = ModMonitorTarget()
