"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedCreateUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateUserMonitor
    target = UserMonitorTarget()
