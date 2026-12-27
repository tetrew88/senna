"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.processMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorOperationError
    target = ProcessMonitorTarget()
