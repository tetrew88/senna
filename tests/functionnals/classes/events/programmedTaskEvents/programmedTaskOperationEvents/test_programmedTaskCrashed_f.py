"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskCrashed import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskCrashed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskCrashed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskCrashed
    target = ProgrammedTaskTarget()
