"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedRegisterUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterUserMonitor
    target = UserMonitorTarget()
