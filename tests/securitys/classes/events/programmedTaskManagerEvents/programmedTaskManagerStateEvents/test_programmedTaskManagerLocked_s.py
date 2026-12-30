"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerLocked
    target = ProgrammedTaskManagerTarget()
