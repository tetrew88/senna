"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedLoadProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProcessMonitor
    target = ProcessMonitorTarget()
