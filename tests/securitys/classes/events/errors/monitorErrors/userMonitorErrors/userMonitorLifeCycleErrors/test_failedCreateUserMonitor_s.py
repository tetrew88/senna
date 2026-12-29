"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedCreateUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateUserMonitor
    target = UserMonitorTarget()
