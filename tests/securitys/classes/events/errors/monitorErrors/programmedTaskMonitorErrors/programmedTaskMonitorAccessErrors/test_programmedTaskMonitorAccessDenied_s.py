"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.programmedTaskMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorAccessDenied
    target = ProgrammedTaskMonitorTarget()
