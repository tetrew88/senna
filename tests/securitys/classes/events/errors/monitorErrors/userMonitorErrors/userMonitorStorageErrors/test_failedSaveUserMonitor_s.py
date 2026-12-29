"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedSaveUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveUserMonitor
    target = UserMonitorTarget()
