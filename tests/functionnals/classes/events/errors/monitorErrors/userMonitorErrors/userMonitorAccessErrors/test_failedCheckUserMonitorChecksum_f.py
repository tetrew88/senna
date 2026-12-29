"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.failedCheckUserMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserMonitorChecksum
    target = UserMonitorTarget()
