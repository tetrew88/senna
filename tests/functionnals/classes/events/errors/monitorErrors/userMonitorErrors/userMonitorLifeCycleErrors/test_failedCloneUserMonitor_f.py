"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedCloneUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneUserMonitor
    target = UserMonitorTarget()
