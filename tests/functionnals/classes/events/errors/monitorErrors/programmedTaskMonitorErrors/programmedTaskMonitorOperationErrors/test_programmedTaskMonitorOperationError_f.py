"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.programmedTaskMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorOperationError
    target = ProgrammedTaskMonitorTarget()
