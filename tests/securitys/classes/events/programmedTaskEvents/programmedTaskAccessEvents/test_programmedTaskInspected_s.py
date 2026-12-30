"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskInspected
    target = ProgrammedTaskTarget()
