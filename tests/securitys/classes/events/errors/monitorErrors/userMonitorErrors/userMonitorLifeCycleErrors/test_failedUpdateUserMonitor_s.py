"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedUpdateUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserMonitor
    target = UserMonitorTarget()
