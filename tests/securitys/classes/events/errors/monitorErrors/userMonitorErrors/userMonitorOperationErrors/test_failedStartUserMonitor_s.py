"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStartUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartUserMonitor
    target = UserMonitorTarget()
