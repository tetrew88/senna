"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskNotFound
    target = ProgrammedTaskTarget()
