"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorActiveError
    target = ProgrammedTaskMonitorTarget()
