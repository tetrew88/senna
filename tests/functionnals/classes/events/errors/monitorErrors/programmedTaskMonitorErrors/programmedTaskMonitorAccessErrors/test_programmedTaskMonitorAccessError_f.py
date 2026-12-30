"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.programmedTaskMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorAccessError
    target = ProgrammedTaskMonitorTarget()
