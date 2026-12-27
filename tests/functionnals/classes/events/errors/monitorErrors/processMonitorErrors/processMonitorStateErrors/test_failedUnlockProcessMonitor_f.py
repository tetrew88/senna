"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedUnlockProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProcessMonitor
    target = ProcessMonitorTarget()
