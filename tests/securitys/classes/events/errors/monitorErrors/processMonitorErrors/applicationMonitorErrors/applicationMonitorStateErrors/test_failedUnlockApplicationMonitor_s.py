"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedUnlockApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockApplicationMonitor
    target = ApplicationMonitorTarget()
