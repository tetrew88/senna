"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.programmedTaskManagerAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerAccessError
    target = ProgrammedTaskManagerTarget()
