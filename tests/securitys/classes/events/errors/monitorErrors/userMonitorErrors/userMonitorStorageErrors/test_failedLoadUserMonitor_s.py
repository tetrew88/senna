"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedLoadUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadUserMonitor
    target = UserMonitorTarget()
