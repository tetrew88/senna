"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerTagsEvents.programmedTaskManagerTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerTagRemoved
    target = ProgrammedTaskManagerTarget()
