"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorActiveError
    target = ProgrammedTaskMonitorTarget()
