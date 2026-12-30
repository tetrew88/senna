"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.programmedTaskMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorOperationError
    target = ProgrammedTaskMonitorTarget()
