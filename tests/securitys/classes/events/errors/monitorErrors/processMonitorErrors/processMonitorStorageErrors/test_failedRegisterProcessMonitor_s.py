"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedRegisterProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProcessMonitor
    target = ProcessMonitorTarget()
