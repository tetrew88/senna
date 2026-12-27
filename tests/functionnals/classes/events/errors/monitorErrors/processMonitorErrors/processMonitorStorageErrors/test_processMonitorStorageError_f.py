"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.processMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStorageError
    target = ProcessMonitorTarget()
