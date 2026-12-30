"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorPriorityError
    target = ProgrammedTaskMonitorTarget()
