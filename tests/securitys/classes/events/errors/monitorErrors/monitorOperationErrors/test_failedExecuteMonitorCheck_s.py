"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedExecuteMonitorCheck import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedExecuteMonitorCheck_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedExecuteMonitorCheck

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedExecuteMonitorCheck
    target = MonitorTarget()
