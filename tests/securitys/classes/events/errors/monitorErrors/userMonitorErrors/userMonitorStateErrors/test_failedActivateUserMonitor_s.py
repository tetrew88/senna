"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedActivateUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateUserMonitor
    target = UserMonitorTarget()
