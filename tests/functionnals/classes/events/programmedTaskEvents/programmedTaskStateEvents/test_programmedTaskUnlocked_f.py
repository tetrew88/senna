"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskUnlocked
    target = ProgrammedTaskTarget()
