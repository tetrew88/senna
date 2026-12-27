"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.failedSaveProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProcessMonitor
    target = ProcessMonitorTarget()
