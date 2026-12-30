"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.programmedTaskManagerOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerOperationError
    target = ProgrammedTaskManagerTarget()
