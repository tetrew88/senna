"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerTagsErrors.programmedTaskManagerTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTagsError
    target = ProgrammedTaskManagerTarget()
