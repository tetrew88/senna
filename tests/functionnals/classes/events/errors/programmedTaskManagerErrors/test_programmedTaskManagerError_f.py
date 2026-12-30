"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerError
    target = ProgrammedTaskManagerTarget()
