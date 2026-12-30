"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorInactiveError
    target = ProgrammedTaskMonitorTarget()
