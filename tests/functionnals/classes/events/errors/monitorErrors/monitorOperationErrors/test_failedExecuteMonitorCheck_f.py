"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedExecuteMonitorCheck import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedExecuteMonitorCheck_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedExecuteMonitorCheck

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedExecuteMonitorCheck
    target = MonitorTarget()
