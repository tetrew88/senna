"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorLockedError
    target = ProgrammedTaskMonitorTarget()
