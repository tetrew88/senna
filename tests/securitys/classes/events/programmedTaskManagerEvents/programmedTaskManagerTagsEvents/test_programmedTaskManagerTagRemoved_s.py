"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTagRemoved
    target = ProgrammedTaskManagerTarget()
