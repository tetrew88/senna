"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedLoadUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadUserMonitor
    target = UserMonitorTarget()
