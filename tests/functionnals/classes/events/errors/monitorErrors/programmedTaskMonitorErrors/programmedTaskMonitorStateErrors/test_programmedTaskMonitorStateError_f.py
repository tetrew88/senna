"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorStateError
    target = ProgrammedTaskMonitorTarget()
