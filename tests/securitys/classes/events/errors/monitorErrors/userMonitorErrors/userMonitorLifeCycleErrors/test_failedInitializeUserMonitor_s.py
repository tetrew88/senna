"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedInitializeUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeUserMonitor
    target = UserMonitorTarget()
