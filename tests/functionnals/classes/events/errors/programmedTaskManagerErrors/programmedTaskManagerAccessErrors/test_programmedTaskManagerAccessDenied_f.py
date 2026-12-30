"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.programmedTaskManagerAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerAccessDenied
    target = ProgrammedTaskManagerTarget()
