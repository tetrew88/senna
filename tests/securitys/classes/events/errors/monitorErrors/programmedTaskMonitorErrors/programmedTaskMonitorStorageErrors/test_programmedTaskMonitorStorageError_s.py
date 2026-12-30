"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStorageErrors.programmedTaskMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorStorageError
    target = ProgrammedTaskMonitorTarget()
