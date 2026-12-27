"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedCheckProcesses import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcesses_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcesses

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcesses
    target = ProcessMonitorTarget()
