"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedCloneUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneUserMonitor
    target = UserMonitorTarget()
