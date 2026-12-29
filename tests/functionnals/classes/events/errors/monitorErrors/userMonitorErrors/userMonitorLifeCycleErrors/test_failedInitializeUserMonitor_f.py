"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedInitializeUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeUserMonitor
    target = UserMonitorTarget()
