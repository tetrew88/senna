"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerError
    target = ProgrammedTaskManagerTarget()
