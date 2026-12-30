"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.programmedTaskStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskStorageError
    target = ProgrammedTaskTarget()
