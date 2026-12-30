"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorError
    target = ProgrammedTaskMonitorTarget()
