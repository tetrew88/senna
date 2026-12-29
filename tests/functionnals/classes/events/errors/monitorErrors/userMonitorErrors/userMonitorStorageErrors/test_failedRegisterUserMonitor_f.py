"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedRegisterUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterUserMonitor
    target = UserMonitorTarget()
