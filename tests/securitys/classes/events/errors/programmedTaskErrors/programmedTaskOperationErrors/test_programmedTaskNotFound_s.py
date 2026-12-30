"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskNotFound
    target = ProgrammedTaskTarget()
