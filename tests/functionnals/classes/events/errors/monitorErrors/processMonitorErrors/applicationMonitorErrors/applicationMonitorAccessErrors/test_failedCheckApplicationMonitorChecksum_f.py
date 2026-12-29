"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.failedCheckApplicationMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationMonitorChecksum
    target = ApplicationMonitorTarget()
