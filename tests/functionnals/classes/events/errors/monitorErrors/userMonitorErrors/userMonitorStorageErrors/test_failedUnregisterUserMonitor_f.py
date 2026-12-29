"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedUnregisterUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterUserMonitor
    target = UserMonitorTarget()
