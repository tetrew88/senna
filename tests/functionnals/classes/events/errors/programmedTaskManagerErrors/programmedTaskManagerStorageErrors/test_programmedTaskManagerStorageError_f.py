"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.programmedTaskManagerStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStorageError
    target = ProgrammedTaskManagerTarget()
