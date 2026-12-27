"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedUnregisterProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProcessMonitor
    target = ProcessMonitorTarget()
