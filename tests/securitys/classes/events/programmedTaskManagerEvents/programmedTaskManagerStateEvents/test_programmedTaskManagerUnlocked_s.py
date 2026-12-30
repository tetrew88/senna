"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerUnlocked
    target = ProgrammedTaskManagerTarget()
