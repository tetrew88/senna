"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskLate import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskLate_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskLate

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskLate
    target = ProgrammedTaskTarget()
