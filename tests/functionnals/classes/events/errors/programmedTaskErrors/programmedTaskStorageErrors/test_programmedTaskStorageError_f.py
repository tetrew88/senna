"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.programmedTaskStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskStorageError
    target = ProgrammedTaskTarget()
