"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.processMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorOperationError
    target = ProcessMonitorTarget()
