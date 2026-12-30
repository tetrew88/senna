"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerInspected
    target = ProgrammedTaskManagerTarget()
