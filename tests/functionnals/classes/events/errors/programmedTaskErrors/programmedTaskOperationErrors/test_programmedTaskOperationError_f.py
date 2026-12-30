"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskOperationError
    target = ProgrammedTaskTarget()
