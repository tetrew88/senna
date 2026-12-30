"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.programmedTaskManagerOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerOperationError
    target = ProgrammedTaskManagerTarget()
