"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorUnlockedError
    target = ProgrammedTaskMonitorTarget()
