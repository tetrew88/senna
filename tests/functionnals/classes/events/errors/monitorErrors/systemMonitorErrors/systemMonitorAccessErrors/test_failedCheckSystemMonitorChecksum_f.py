"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.failedCheckSystemMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemMonitorChecksum
    target = SystemMonitorTarget()
