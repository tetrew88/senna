"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskLocked
    target = ProgrammedTaskTarget()
