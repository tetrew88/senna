"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorUnlockedError
    target = ProgrammedTaskMonitorTarget()
