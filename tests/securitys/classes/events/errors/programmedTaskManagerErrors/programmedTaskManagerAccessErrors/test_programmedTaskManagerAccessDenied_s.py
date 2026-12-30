"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.programmedTaskManagerAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerAccessDenied
    target = ProgrammedTaskManagerTarget()
