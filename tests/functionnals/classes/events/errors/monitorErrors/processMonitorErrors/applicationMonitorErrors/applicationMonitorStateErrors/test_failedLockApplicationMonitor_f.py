"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedLockApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockApplicationMonitor
    target = ApplicationMonitorTarget()
