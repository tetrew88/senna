"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.programmedTaskMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorAccessDenied
    target = ProgrammedTaskMonitorTarget()
