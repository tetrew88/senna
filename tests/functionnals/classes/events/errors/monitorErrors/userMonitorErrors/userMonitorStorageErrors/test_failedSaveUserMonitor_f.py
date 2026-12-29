"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedSaveUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveUserMonitor
    target = UserMonitorTarget()
