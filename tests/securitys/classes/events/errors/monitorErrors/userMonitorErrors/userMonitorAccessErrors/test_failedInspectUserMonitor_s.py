"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.failedInspectUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectUserMonitor
    target = UserMonitorTarget()
