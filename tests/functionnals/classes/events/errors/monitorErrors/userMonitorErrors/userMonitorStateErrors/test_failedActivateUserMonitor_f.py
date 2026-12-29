"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedActivateUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateUserMonitor
    target = UserMonitorTarget()
