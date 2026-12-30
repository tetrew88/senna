"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerUnlocked
    target = ProgrammedTaskManagerTarget()
