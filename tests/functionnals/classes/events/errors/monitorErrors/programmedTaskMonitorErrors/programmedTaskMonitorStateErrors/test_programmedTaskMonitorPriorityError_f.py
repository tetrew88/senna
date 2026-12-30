"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorPriorityError
    target = ProgrammedTaskMonitorTarget()
