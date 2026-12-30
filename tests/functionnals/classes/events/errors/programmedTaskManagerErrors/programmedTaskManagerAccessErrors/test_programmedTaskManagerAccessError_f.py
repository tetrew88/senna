"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.programmedTaskManagerAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerAccessError
    target = ProgrammedTaskManagerTarget()
