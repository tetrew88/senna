"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorError
    target = ProgrammedTaskMonitorTarget()
