"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedActivateProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProcessMonitor
    target = ProcessMonitorTarget()
