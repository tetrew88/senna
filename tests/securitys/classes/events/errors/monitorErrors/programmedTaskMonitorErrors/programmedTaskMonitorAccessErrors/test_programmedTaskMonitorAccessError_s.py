"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.programmedTaskMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorAccessError
    target = ProgrammedTaskMonitorTarget()
