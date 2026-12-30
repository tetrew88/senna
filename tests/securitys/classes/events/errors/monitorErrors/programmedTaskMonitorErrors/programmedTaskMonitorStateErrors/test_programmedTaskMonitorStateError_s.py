"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorStateError
    target = ProgrammedTaskMonitorTarget()
