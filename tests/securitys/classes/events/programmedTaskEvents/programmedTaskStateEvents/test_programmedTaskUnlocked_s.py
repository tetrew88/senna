"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskUnlocked
    target = ProgrammedTaskTarget()
