"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.failedCheckEventMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEventMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEventMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEventMonitorChecksum
    target = EventMonitorTarget()
