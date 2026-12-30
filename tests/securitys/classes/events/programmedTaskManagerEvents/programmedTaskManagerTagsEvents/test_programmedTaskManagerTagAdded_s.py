"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTagAdded
    target = ProgrammedTaskManagerTarget()
