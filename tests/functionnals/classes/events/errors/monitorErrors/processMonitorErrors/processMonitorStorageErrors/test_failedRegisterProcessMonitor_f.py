"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedRegisterProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProcessMonitor
    target = ProcessMonitorTarget()
