"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedLockMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockMonitor
    target = MonitorTarget()
