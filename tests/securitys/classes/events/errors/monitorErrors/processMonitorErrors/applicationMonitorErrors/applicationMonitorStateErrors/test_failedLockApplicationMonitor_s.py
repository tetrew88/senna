"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedLockApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockApplicationMonitor
    target = ApplicationMonitorTarget()
