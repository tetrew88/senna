"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedDisableUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableUserMonitor
    target = UserMonitorTarget()
