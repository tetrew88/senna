"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.programmedTaskOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskOperationError
    target = ProgrammedTaskTarget()
