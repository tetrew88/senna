"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskLate import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskLate_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskLate

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskLate
    target = ProgrammedTaskTarget()
