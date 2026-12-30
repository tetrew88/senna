"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStorageErrors.programmedTaskManagerStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStorageError
    target = ProgrammedTaskManagerTarget()
