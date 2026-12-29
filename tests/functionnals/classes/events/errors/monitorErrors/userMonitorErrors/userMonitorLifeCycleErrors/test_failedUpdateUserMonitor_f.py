"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedUpdateUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserMonitor
    target = UserMonitorTarget()
