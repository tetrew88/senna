"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskCrashed
    target = ProgrammedTaskTarget()
