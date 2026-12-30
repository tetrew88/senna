"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskLocked
    target = ProgrammedTaskTarget()
