"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedCheckProcesses import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcesses_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcesses

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcesses
    target = ProcessMonitorTarget()
