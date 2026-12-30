"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.programmedTaskManagerTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerTagsError
    target = ProgrammedTaskManagerTarget()
