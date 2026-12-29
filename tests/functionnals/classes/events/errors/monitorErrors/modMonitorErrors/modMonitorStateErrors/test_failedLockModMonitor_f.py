"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedLockModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockModMonitor
    target = ModMonitorTarget()
