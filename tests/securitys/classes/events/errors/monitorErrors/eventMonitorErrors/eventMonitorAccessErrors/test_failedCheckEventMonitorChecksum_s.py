"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.failedCheckEventMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEventMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEventMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEventMonitorChecksum
    target = EventMonitorTarget()
