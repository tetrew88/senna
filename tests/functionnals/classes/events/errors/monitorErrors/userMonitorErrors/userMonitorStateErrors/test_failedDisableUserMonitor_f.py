"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedDisableUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableUserMonitor
    target = UserMonitorTarget()
