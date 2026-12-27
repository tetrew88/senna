"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.processMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStorageError
    target = ProcessMonitorTarget()
