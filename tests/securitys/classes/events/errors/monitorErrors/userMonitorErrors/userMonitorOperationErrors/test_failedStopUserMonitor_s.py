"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStopUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopUserMonitor
    target = UserMonitorTarget()
