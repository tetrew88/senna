"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedDisableProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProcessMonitor
    target = ProcessMonitorTarget()
