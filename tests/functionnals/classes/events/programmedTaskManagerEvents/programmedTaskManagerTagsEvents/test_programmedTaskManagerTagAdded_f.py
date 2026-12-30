"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerTagAdded
    target = ProgrammedTaskManagerTarget()
