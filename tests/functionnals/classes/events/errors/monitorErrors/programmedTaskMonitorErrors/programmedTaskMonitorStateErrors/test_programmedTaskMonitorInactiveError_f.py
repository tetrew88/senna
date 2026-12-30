"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorInactiveError
    target = ProgrammedTaskMonitorTarget()
